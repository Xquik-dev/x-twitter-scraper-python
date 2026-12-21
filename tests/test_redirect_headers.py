# SPDX-FileCopyrightText: 2026 Xquik contributors
# SPDX-License-Identifier: Apache-2.0

from __future__ import annotations

import httpx
import pytest
from respx import MockRouter

from x_twitter_scraper import (
    APIStatusError,
    XTwitterScraper,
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

    def respond(request: httpx.Request) -> httpx.Response:
        headers.append(httpx.Headers(request.headers))
        if request.url.path == "/start":
            port = 443 if request.url.scheme == "https" else 80
            return httpx.Response(302, headers={"Location": f"{origin}:{port}/next"})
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
            http_client=DefaultHttpxClient(transport=transport),
        ) as client:
            response = client.get("/start", cast_to=httpx.Response)
    else:
        http_client = DefaultAioHttpClient if backend == "aiohttp" else DefaultAsyncHttpxClient
        async with AsyncXTwitterScraper(
            base_url=origin,
            api_key="test-key",
            bearer_token="test-token",
            http_client=http_client(transport=transport),
        ) as async_client:
            response = await async_client.get("/start", cast_to=httpx.Response)

    assert response.url == httpx.URL(origin).join(location).join("/end")
    assert [hop.status_code for hop in response.history] == [302, status, 307]
    assert len(headers) == 4
    for sent in headers[:2]:
        assert sent["x-api-key"] == "test-key"
        assert sent["Authorization"] == "Bearer test-token"
    for sent in headers[2:]:
        assert "x-api-key" not in sent
        assert "Authorization" not in sent
        assert sent["X-Xquik-SDK"] == "python"


async def test_defaults_prepare_the_next_request_when_redirects_are_disabled(
    client: XTwitterScraper, async_client: AsyncXTwitterScraper, respx_mock: MockRouter
) -> None:
    target = "https://files.example.test/content"
    respx_mock.get(client.base_url.join("/start")).mock(return_value=httpx.Response(302, headers={"Location": target}))

    with pytest.raises(APIStatusError) as sync_error:
        client.get("/start", options={"follow_redirects": False}, cast_to=httpx.Response)
    with pytest.raises(APIStatusError) as async_error:
        await async_client.get("/start", options={"follow_redirects": False}, cast_to=httpx.Response)

    for error in (sync_error.value, async_error.value):
        assert error.response.status_code == 302
        assert "x-api-key" in error.request.headers
        next_request = error.response.next_request
        assert next_request is not None
        assert next_request.url == httpx.URL(target)
        assert "x-api-key" not in next_request.headers
        assert "Authorization" not in next_request.headers
