# SPDX-FileCopyrightText: 2026 Xquik contributors
#
# SPDX-License-Identifier: Apache-2.0

from __future__ import annotations

import re

import httpx
import pytest

from x_twitter_scraper import ConflictError, XTwitterScraper, AsyncXTwitterScraper

UUID_V4 = re.compile(r"^[0-9a-f]{8}-[0-9a-f]{4}-4[0-9a-f]{3}-[89ab][0-9a-f]{3}-[0-9a-f]{12}$")


def test_sync_client_generates_uuid4_idempotency_keys_for_writes_and_omits_on_get() -> None:
    seen_keys: list[str | None] = []

    def handler(request: httpx.Request) -> httpx.Response:
        seen_keys.append(request.headers.get("Idempotency-Key"))
        return httpx.Response(200, json={"ok": True})

    with XTwitterScraper(
        api_key="xq_test",
        base_url="https://api.example.test/v1",
        http_client=httpx.Client(transport=httpx.MockTransport(handler)),
    ) as client:
        client.get("/x/users/NASA", cast_to=object)
        client.post("/draws", body={"tweetUrl": "https://x.com/a/status/1"}, cast_to=object)
        client.patch("/monitors/42", body={"isActive": False}, cast_to=object)
        client.put("/styles/1", body={"name": "v1"}, cast_to=object)
        client.delete("/monitors/42", cast_to=object)

    assert seen_keys[0] is None
    write_keys = seen_keys[1:]
    assert all(key is not None and UUID_V4.match(key) for key in write_keys)
    assert len(set(write_keys)) == 4


def test_sync_client_reuses_same_idempotency_key_across_retries() -> None:
    seen_keys: list[str] = []
    committed: dict[str, dict[str, str]] = {}
    attempts = 0

    def handler(request: httpx.Request) -> httpx.Response:
        nonlocal attempts
        attempts += 1
        key = request.headers.get("Idempotency-Key") or ""
        seen_keys.append(key)
        if attempts == 1:
            raise httpx.ConnectError("connection reset", request=request)
        if attempts == 2:
            committed[key] = {"id": f"draw_{len(committed) + 1}"}
            return httpx.Response(
                503,
                json={"error": "service_unavailable"},
                headers={"retry-after-ms": "1"},
            )
        existing = committed.setdefault(key, {"id": f"draw_{len(committed) + 1}"})
        return httpx.Response(200, json=existing)

    with XTwitterScraper(
        api_key="xq_test",
        base_url="https://api.example.test/v1",
        max_retries=2,
        http_client=httpx.Client(transport=httpx.MockTransport(handler)),
    ) as client:
        result = client.post("/draws", body={"tweetUrl": "https://x.com/a/status/1"}, cast_to=object)

    assert result == {"id": "draw_1"}
    assert len(seen_keys) == 3
    assert len(set(seen_keys)) == 1
    assert UUID_V4.match(seen_keys[0])
    assert len(committed) == 1


def test_sync_client_preserves_caller_idempotency_key_and_stops_on_conflict() -> None:
    seen_keys: list[str | None] = []
    conflict_attempts = 0

    def handler(request: httpx.Request) -> httpx.Response:
        nonlocal conflict_attempts
        if request.url.path.endswith("/conflict"):
            conflict_attempts += 1
            return httpx.Response(
                409,
                json={"error": "idempotency_conflict"},
                headers={"x-should-retry": "false"},
            )
        seen_keys.append(request.headers.get("Idempotency-Key"))
        return httpx.Response(200, json={"ok": True})

    with XTwitterScraper(
        api_key="xq_test",
        base_url="https://api.example.test/v1",
        max_retries=2,
        http_client=httpx.Client(transport=httpx.MockTransport(handler)),
    ) as client:
        client.post(
            "/draws",
            body={"tweetUrl": "https://x.com/a/status/1"},
            options={"headers": {"Idempotency-Key": "caller-header-key"}},
            cast_to=object,
        )
        client.post(
            "/draws",
            body={"tweetUrl": "https://x.com/a/status/1"},
            options={"idempotency_key": "caller-option-key"},
            cast_to=object,
        )
        with pytest.raises(ConflictError):
            client.post("/conflict", body={}, cast_to=object)

    assert seen_keys == ["caller-header-key", "caller-option-key"]
    assert conflict_attempts == 1


@pytest.mark.anyio
async def test_async_client_reuses_uuid4_idempotency_key_across_retries() -> None:
    seen_keys: list[str | None] = []

    def handler(request: httpx.Request) -> httpx.Response:
        seen_keys.append(request.headers.get("Idempotency-Key"))
        if request.method == "POST" and len(seen_keys) == 2:
            return httpx.Response(503, json={"error": "busy"}, headers={"retry-after-ms": "1"})
        return httpx.Response(200, json={"ok": True})

    async with AsyncXTwitterScraper(
        api_key="xq_test",
        base_url="https://api.example.test/v1",
        max_retries=2,
        http_client=httpx.AsyncClient(transport=httpx.MockTransport(handler)),
    ) as client:
        await client.get("/x/users/NASA", cast_to=object)
        await client.post("/draws", body={"tweetUrl": "https://x.com/a/status/1"}, cast_to=object)

    assert seen_keys[0] is None
    assert seen_keys[1] is not None
    assert UUID_V4.match(seen_keys[1])
    assert seen_keys[1] == seen_keys[2]
