# SPDX-FileCopyrightText: 2026 Xquik contributors
# SPDX-License-Identifier: Apache-2.0

from __future__ import annotations

import httpx
import pytest
from respx import MockRouter
from aiohttp import web
from aiohttp.test_utils import RawTestServer

from x_twitter_scraper import (
    APIStatusError,
    RequestOptions,
    XTwitterScraper,
    APIConnectionError,
    DefaultHttpxClient,
    AsyncXTwitterScraper,
    DefaultAioHttpClient,
    DefaultAsyncHttpxClient,
)


@pytest.mark.parametrize("backend", ["sync", "async", "aiohttp"])
@pytest.mark.parametrize(
    ("origin", "location", "status"),
    [
        ("https://api.example.test", "https://files.example.test/content", 301),
        ("https://api.example.test", "//files.example.test/content", 302),
        ("https://api.example.test", "https://api.example.test:8443/content", 303),
        ("https://api.example.test", "http://api.example.test/content", 307),
        ("http://api.example.test", "https://api.example.test/content", 308),
    ],
)
async def test_redirect_headers_follow_the_origin(backend: str, origin: str, location: str, status: int) -> None:
    headers: list[httpx.Headers] = []
    credentials = {
        "Xquik-Api-Key": "alias-key",
        "pRoXy-Authorization": "Basic dGVzdA==",
        "Cookie": "session=manual",
    }

    def respond(request: httpx.Request) -> httpx.Response:
        headers.append(httpx.Headers(request.headers))
        if request.url.path == "/start":
            port = 443 if request.url.scheme == "https" else 80
            return httpx.Response(
                302, headers={"Location": f"{origin}:{port}/next", "Set-Cookie": "session=stored; Path=/"}
            )
        if request.url.path == "/next":
            return httpx.Response(status, headers={"Location": location})
        if request.url.path == "/content":
            return httpx.Response(307, headers={"Location": "/end"})
        return httpx.Response(200, json={"status": "ok"})

    transport = httpx.MockTransport(respond)
    if backend == "sync":
        with XTwitterScraper(
            base_url=origin,
            api_key="test-key",
            bearer_token="test-token",
            default_headers=credentials,
            http_client=DefaultHttpxClient(transport=transport),
        ) as client:
            response = client.get("/start", cast_to=httpx.Response)
    else:
        http_client = DefaultAioHttpClient if backend == "aiohttp" else DefaultAsyncHttpxClient
        async with AsyncXTwitterScraper(
            base_url=origin,
            api_key="test-key",
            bearer_token="test-token",
            default_headers=credentials,
            http_client=http_client(transport=transport),
        ) as async_client:
            response = await async_client.get("/start", cast_to=httpx.Response)

    assert response.url == httpx.URL(origin).join(location).join("/end")
    assert [hop.status_code for hop in response.history] == [302, status, 307]
    assert len(headers) == 4
    assert headers[0]["Cookie"] == "session=manual"
    assert headers[1]["Cookie"] == "session=stored"
    for sent in headers[:2]:
        assert sent["x-api-key"] == "test-key"
        assert sent["Xquik-Api-Key"] == "alias-key"
        assert sent["Authorization"] == "Bearer test-token"
        assert sent["Proxy-Authorization"] == "Basic dGVzdA=="
    for sent in headers[2:]:
        assert "x-api-key" not in sent
        assert "Xquik-Api-Key" not in sent
        assert "Authorization" not in sent
        assert "Cookie" not in sent
        assert "Proxy-Authorization" not in sent
        assert sent["X-Xquik-SDK"] == "python"


@pytest.mark.parametrize("backend", ["sync", "async", "aiohttp"])
@pytest.mark.parametrize("status", [307, 308])
async def test_guest_wallet_request_stays_on_the_original_origin(backend: str, status: int) -> None:
    origin = "https://api.example.test"
    target = "https://other.example.test/finish"
    sent: list[tuple[str, str, str | None]] = []

    def respond(request: httpx.Request) -> httpx.Response:
        sent.append((request.method, str(request.url), request.headers.get("Idempotency-Key")))
        if request.url.path == "/guest-wallets":
            return httpx.Response(status, headers={"Location": "/retry"})
        if request.url.path == "/retry":
            return httpx.Response(status, headers={"Location": target})
        return httpx.Response(200, json={})

    transport = httpx.MockTransport(respond)
    if backend == "sync":
        with XTwitterScraper(
            base_url=origin, max_retries=0, http_client=DefaultHttpxClient(transport=transport)
        ) as client:
            with pytest.raises(APIConnectionError):
                client.guest_wallets.with_raw_response.create(
                    amount_minor=1000, currency="usd", idempotency_key="wallet-key"
                )
    else:
        http_client = DefaultAioHttpClient if backend == "aiohttp" else DefaultAsyncHttpxClient
        async with AsyncXTwitterScraper(
            base_url=origin, max_retries=0, http_client=http_client(transport=transport)
        ) as async_client:
            with pytest.raises(APIConnectionError):
                await async_client.guest_wallets.with_raw_response.create(
                    amount_minor=1000, currency="usd", idempotency_key="wallet-key"
                )

    assert sent == [
        ("POST", f"{origin}/guest-wallets", "wallet-key"),
        ("POST", f"{origin}/retry", "wallet-key"),
    ]


async def test_aiohttp_does_not_restore_cookies_across_ports() -> None:
    sent: list[tuple[str, str | None]] = []

    async def respond(request: web.BaseRequest) -> web.Response:
        sent.append((request.path, request.headers.get("Cookie")))
        if request.path == "/start":
            return web.Response(status=307, headers={"Location": "/next", "Set-Cookie": "session=stored; Path=/"})
        if request.path == "/next":
            location = target.make_url("/finish").with_host("localhost")
            return web.Response(status=308, headers={"Location": str(location)})
        return web.json_response({})

    async with RawTestServer(respond) as origin, RawTestServer(respond) as target:
        async with AsyncXTwitterScraper(
            base_url=str(origin.make_url("/").with_host("localhost")),
            api_key="test-key",
            http_client=DefaultAioHttpClient(trust_env=False),
        ) as client:
            await client.get("/start", cast_to=httpx.Response)

    assert sent == [("/start", None), ("/next", "session=stored"), ("/finish", None)]


@pytest.mark.parametrize("backend", ["sync", "async"])
async def test_custom_clients_can_disable_redirects(backend: str) -> None:
    origin = "https://api.example.test"
    sent: list[str] = []

    def respond(request: httpx.Request) -> httpx.Response:
        sent.append(str(request.url))
        return httpx.Response(307, headers={"Location": "https://other.example.test/finish"})

    transport = httpx.MockTransport(respond)
    with pytest.raises(APIStatusError) as error:
        if backend == "sync":
            with XTwitterScraper(
                base_url=origin,
                api_key="test-key",
                http_client=httpx.Client(transport=transport, follow_redirects=False),
            ) as client:
                client.get("/start", cast_to=httpx.Response)
        else:
            async with AsyncXTwitterScraper(
                base_url=origin,
                api_key="test-key",
                http_client=httpx.AsyncClient(transport=transport, follow_redirects=False),
            ) as async_client:
                await async_client.get("/start", cast_to=httpx.Response)

    assert error.value.response.status_code == 307
    assert sent == [f"{origin}/start"]


async def test_defaults_prepare_the_next_request_when_redirects_are_disabled(
    client: XTwitterScraper, async_client: AsyncXTwitterScraper, respx_mock: MockRouter
) -> None:
    target = "https://files.example.test/content"
    respx_mock.get(client.base_url.join("/start")).mock(return_value=httpx.Response(302, headers={"Location": target}))
    options: RequestOptions = {"follow_redirects": False, "headers": {"iDeMpOtEnCy-KeY": "request-key"}}

    with pytest.raises(APIStatusError) as sync_error:
        client.get("/start", options=options, cast_to=httpx.Response)
    with pytest.raises(APIStatusError) as async_error:
        await async_client.get("/start", options=options, cast_to=httpx.Response)

    for error in (sync_error.value, async_error.value):
        assert error.response.status_code == 302
        assert "x-api-key" in error.request.headers
        assert error.request.headers["Idempotency-Key"] == "request-key"
        next_request = error.response.next_request
        assert next_request is not None
        assert next_request.url == httpx.URL(target)
        assert "x-api-key" not in next_request.headers
        assert "Authorization" not in next_request.headers
        assert "Idempotency-Key" not in next_request.headers
