# SPDX-FileCopyrightText: 2026 Xquik contributors
#
# SPDX-License-Identifier: Apache-2.0

from __future__ import annotations

import re
import logging
from typing import Callable, Iterator

import httpx
import pytest

from x_twitter_scraper import (
    Stream,
    APIStatusError,
    RequestOptions,
    XTwitterScraper,
    APIConnectionError,
    DefaultHttpxClient,
    AsyncXTwitterScraper,
    XTwitterScraperError,
    DefaultAsyncHttpxClient,
)
from x_twitter_scraper._utils import _logs

ORIGIN = "https://xquik.test/api/v1"
BACKENDS = ["sync", "async"]


def markers(caplog: pytest.LogCaptureFixture) -> list[str]:
    return re.findall(r"synthetic-marker-[a-z-]+", caplog.text)


async def post(
    backend: str,
    respond: Callable[[httpx.Request], httpx.Response],
    path: str = "/x/accounts",
    *,
    base_url: str = ORIGIN,
    body: dict[str, str] | None = None,
    options: RequestOptions | None = None,
) -> httpx.Response:
    transport = httpx.MockTransport(respond)
    if backend == "sync":
        with XTwitterScraper(
            base_url=base_url,
            api_key="synthetic-marker-api-key",
            bearer_token="synthetic-marker-bearer",
            max_retries=0,
            http_client=DefaultHttpxClient(transport=transport),
        ) as client:
            return client.post(path, cast_to=httpx.Response, body=body, options=options or {})
    async with AsyncXTwitterScraper(
        base_url=base_url,
        api_key="synthetic-marker-api-key",
        bearer_token="synthetic-marker-bearer",
        max_retries=0,
        http_client=DefaultAsyncHttpxClient(transport=transport),
    ) as async_client:
        return await async_client.post(path, cast_to=httpx.Response, body=body, options=options or {})


@pytest.fixture
def info_from_environment(monkeypatch: pytest.MonkeyPatch) -> Iterator[None]:
    loggers = [logging.getLogger(name) for name in ("x_twitter_scraper", "httpx")]
    levels = [logger.level for logger in loggers]
    monkeypatch.setenv("X_TWITTER_SCRAPER_LOG", "info")
    _logs.setup_logging()
    yield
    for logger, level in zip(loggers, levels, strict=True):
        logger.setLevel(level)


@pytest.mark.parametrize("backend", BACKENDS)
async def test_logs_hold_named_request_fields(backend: str, caplog: pytest.LogCaptureFixture) -> None:
    sent: list[httpx.Request] = []

    def respond(request: httpx.Request) -> httpx.Response:
        sent.append(request)
        return httpx.Response(200, json={})

    await post(
        backend,
        respond,
        base_url="https://user:synthetic-marker-userinfo@xquik.test/api/v1",
        body={"password": "synthetic-marker-password", "totp_secret": "synthetic-marker-totp"},
        options={
            "headers": {
                "Cookie": "synthetic-marker-cookie",
                "Proxy-Authorization": "synthetic-marker-proxy",
                "X-Gateway-Token": "synthetic-marker-gateway",
            },
            "params": {"token": "synthetic-marker-query"},
            "extra_json": {"email": "synthetic-marker-email"},
            "idempotency_key": "synthetic-marker-idempotency",
        },
    )

    assert b"synthetic-marker-password" in sent[0].content
    assert markers(caplog) == []
    assert "Sending HTTP Request: POST https://xquik.test/api/v1/x/accounts?token=***" in caplog.text


@pytest.mark.parametrize("backend", BACKENDS)
async def test_logs_hold_named_response_fields(backend: str, caplog: pytest.LogCaptureFixture) -> None:
    def respond(_: httpx.Request) -> httpx.Response:
        return httpx.Response(
            200,
            json={"api_key": "synthetic-marker-issued-key"},
            headers={
                "Location": "https://xquik.test/synthetic-marker-location",
                "Set-Cookie": "session=synthetic-marker-set-cookie",
                "X-Request-Id": "req_example",
                "X-Session-Token": "synthetic-marker-session",
            },
        )

    response = await post(backend, respond)

    assert response.json() == {"api_key": "synthetic-marker-issued-key"}
    assert markers(caplog) == []
    assert "'x-request-id': 'req_example'" in caplog.text
    assert "'x-session-token': '***'" in caplog.text


@pytest.mark.parametrize("backend", BACKENDS)
async def test_requests_log_nothing_at_the_default_level(backend: str, caplog: pytest.LogCaptureFixture) -> None:
    caplog.set_level(logging.WARNING, logger="x_twitter_scraper")

    def respond(_: httpx.Request) -> httpx.Response:
        return httpx.Response(200, json={})

    await post(backend, respond)

    assert caplog.text == ""


@pytest.mark.usefixtures("info_from_environment")
@pytest.mark.parametrize("backend", BACKENDS)
async def test_info_logs_omit_query_values_and_redirect_targets(backend: str, caplog: pytest.LogCaptureFixture) -> None:
    def respond(request: httpx.Request) -> httpx.Response:
        if request.url.host == "pay.test":
            return httpx.Response(200, json={})
        return httpx.Response(303, headers={"Location": "https://pay.test/synthetic-marker-path"})

    await post(backend, respond, options={"params": {"token": "synthetic-marker-query"}})

    assert markers(caplog) == []
    assert 'POST https://xquik.test/api/v1/x/accounts?token=*** "200 OK"' in caplog.text


@pytest.mark.parametrize("backend", BACKENDS)
async def test_logs_omit_the_url_and_body_of_a_failed_response(backend: str, caplog: pytest.LogCaptureFixture) -> None:
    def respond(_: httpx.Request) -> httpx.Response:
        return httpx.Response(500, text="synthetic-marker-error-body", headers={"Retry-After-Ms": "1"})

    with pytest.raises(APIStatusError):
        await post(backend, respond, "/x/accounts?token=synthetic-marker-query", options={"max_retries": 1})

    assert markers(caplog) == []
    assert "Retrying request to /x/accounts?token=*** in" in caplog.text
    assert "Encountered httpx.HTTPStatusError" in caplog.text


@pytest.mark.parametrize("backend", BACKENDS)
async def test_logs_name_a_connection_error_without_its_message(backend: str, caplog: pytest.LogCaptureFixture) -> None:
    def respond(_: httpx.Request) -> httpx.Response:
        raise httpx.ProxyError("synthetic-marker-proxy") from ConnectionRefusedError("synthetic-marker-cause")

    with pytest.raises(APIConnectionError):
        await post(backend, respond)

    assert markers(caplog) == []
    assert "Encountered ProxyError from ConnectionRefusedError" in caplog.text


@pytest.mark.parametrize("client", [XTwitterScraper, AsyncXTwitterScraper])
@pytest.mark.parametrize("credential", ["api_key", "bearer_token"])
@pytest.mark.parametrize("value", ["synthetic\nmarker", "synthetic-marker-\u00e9"])
def test_clients_reject_a_credential_that_headers_reject(
    client: type[XTwitterScraper] | type[AsyncXTwitterScraper], credential: str, value: str
) -> None:
    with pytest.raises(XTwitterScraperError, match=credential) as error:
        client(
            base_url=ORIGIN,
            api_key=value if credential == "api_key" else None,
            bearer_token=value if credential == "bearer_token" else None,
        )

    assert "synthetic" not in str(error.value)


def test_clients_trim_a_credential() -> None:
    with XTwitterScraper(base_url=ORIGIN, api_key=" synthetic-key\n") as client:
        assert client.api_key == "synthetic-key"


def test_logs_name_a_malformed_stream_event(caplog: pytest.LogCaptureFixture) -> None:
    def respond(_: httpx.Request) -> httpx.Response:
        return httpx.Response(
            200,
            content=b'data: {"secret":"synthetic-marker-event"\n\n',
            headers={"Content-Type": "text/event-stream", "Set-Cookie": "synthetic-marker-set-cookie"},
        )

    with XTwitterScraper(
        base_url=ORIGIN,
        api_key="synthetic-marker-api-key",
        http_client=DefaultHttpxClient(transport=httpx.MockTransport(respond)),
    ) as client:
        stream = client.get("/events/stream", cast_to=object, stream=True, stream_cls=Stream[object])
        with pytest.raises(ValueError, match="delimiter"):
            next(stream)

    assert markers(caplog) == []
