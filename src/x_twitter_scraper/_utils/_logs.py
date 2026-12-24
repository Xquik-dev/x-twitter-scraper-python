# SPDX-FileCopyrightText: 2026 Xquik contributors
#
# SPDX-License-Identifier: Apache-2.0

from __future__ import annotations

import os
import logging
from urllib.parse import quote

import httpx

logger: logging.Logger = logging.getLogger("x_twitter_scraper")

_HEADERS_LOGGED_BY_VALUE = frozenset(
    {
        "content-length",
        "content-type",
        "date",
        "retry-after",
        "retry-after-ms",
        "x-request-id",
        "x-should-retry",
    }
)


def format_headers(headers: httpx.Headers) -> dict[str, str]:
    return {name: value if name in _HEADERS_LOGGED_BY_VALUE else "***" for name, value in headers.items()}


def format_url(value: str | httpx.URL) -> str:
    """Keep the origin, path and query parameter names of a URL."""
    url = httpx.URL(value)
    query = "&".join(f"{quote(name, safe='')}=***" for name in url.params)
    return str(url.copy_with(userinfo=b"", query=query.encode() if query else None, fragment=None))


def format_error(error: BaseException) -> str:
    """Name an error and up to 4 of its causes."""
    names: list[str] = []
    cause: BaseException | None = error
    while cause is not None and len(names) < 5:
        names.append(type(cause).__name__)
        cause = cause.__cause__
    return " from ".join(names)


def _basic_config() -> None:
    logging.basicConfig(
        format="[%(asctime)s - %(name)s:%(lineno)d - %(levelname)s] %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
    )


def setup_logging() -> None:
    env = os.environ.get("X_TWITTER_SCRAPER_LOG")
    if env == "debug":
        _basic_config()
        logger.setLevel(logging.DEBUG)
    elif env == "info":
        _basic_config()
        logger.setLevel(logging.INFO)
