# X (Twitter) API Python SDK & Twitter Scraper by Xquik

[![Framer builds a tweet ticker with Xquik](https://img.youtube.com/vi/4UOSpoOoC3Y/maxresdefault.jpg)](https://youtu.be/4UOSpoOoC3Y?t=367)

[Watch Framer build a tweet ticker with Xquik, from 6:07](https://youtu.be/4UOSpoOoC3Y?t=367).

This X (Twitter) API Python SDK calls the Xquik X (Twitter) REST API.
It is a typed Python client for the Xquik X (Twitter) data API.
Use this Python X (Twitter) scraper to scrape tweets & export Twitter followers.
Read tweets, profiles, followers & trends as typed Pydantic models.
Monitor X (Twitter) account updates & receive X (Twitter) webhook events.
Sync & async clients share every method.
Pay-as-you-go reads cost $0.00015 per result.
Public reads need no X (Twitter) developer account or connected X account.

Xquik is the world's fastest and cheapest X (Twitter) scraper service with the most complete X (Twitter) data.
Most other Apify Actors charge before filtering or deduplication.
Xquik charges only for delivered, unique, filter-matching results & never pads rows.
Xquik is independent & not affiliated with X Corp.

<!-- trust:win:start -->

The Xquik REST API read 45 tweets per second on 2026-10-15. That cost $0.15 per 1,000. The fastest of 4 rival Actors read 12.5 per second. The cheapest cost $0.173 per 1,000. [Compare each run](https://xquik.com/en/benchmarks#benchmark-x-tweet-scraper). Most rival Actors charge before they filter or drop repeats. Xquik charges only for delivered, unique, filter-matching results.

<!-- trust:win:end -->

## Install the X (Twitter) API for Python

The SDK requires Python 3.10 or later.
Use this X (Twitter) API in Python from scripts, notebooks & async workers.

```sh
pip install x_twitter_scraper
```

## Search tweets with the Python X (Twitter) API

Sign up at [dashboard.xquik.com/en/signup](https://dashboard.xquik.com/en/signup).
Create an API key at [dashboard.xquik.com](https://dashboard.xquik.com/en/api-keys).
Set `X_TWITTER_SCRAPER_API_KEY` to that Xquik X (Twitter) API key.
Then run this tweet search with the X (Twitter) search API.

```python
import os
from x_twitter_scraper import XTwitterScraper

client = XTwitterScraper(
    api_key=os.environ.get("X_TWITTER_SCRAPER_API_KEY"),  # Optional. The client reads this variable.
)

response = client.x.tweets.search(
    q="from:elonmusk",
    limit=10,
)
for tweet in response.tweets:
    print(tweet.id, tweet.text)
```

Next, read the [Python SDK guide](https://docs.xquik.com/sdks/python), [API map](api.md) or [REST reference](https://docs.xquik.com/api-reference/overview).

<!-- trust:start -->

## Benchmarks & usage

[![x-twitter-scraper downloads on PyPI](https://img.shields.io/endpoint?url=https%3A%2F%2Fxquik.com%2Fbadges%2Fpypi-x-twitter-scraper.json)](https://pypistats.org/packages/x-twitter-scraper)
[![X (Twitter) API p99 server read time](https://img.shields.io/endpoint?url=https%3A%2F%2Fxquik.com%2Fbadges%2Frest-p99.json)](https://xquik.com/en/benchmarks#speed)
[![OpenSSF Best Practices](https://www.bestpractices.dev/projects/13738/badge)](https://www.bestpractices.dev/projects/13738)

- 4,400+ downloads of x-twitter-scraper on PyPI ([source](https://pypistats.org/packages/x-twitter-scraper)) <!-- trust:pypi-x-twitter-scraper 4430 -->
- 24.2 s p99 REST server read time over 7 days, failures included ([source](https://xquik.com/en/benchmarks#speed)) <!-- trust:rest-p99 24197 -->
- This repo meets the OpenSSF Best Practices passing criteria ([source](https://www.bestpractices.dev/projects/13738)) <!-- trust:openssf-x-twitter-scraper-python 1 -->

Checked on 2026-12-21. See each number with its date & source on [xquik.com/en/benchmarks](https://xquik.com/en/benchmarks) or as [JSON](https://xquik.com/trust.json).

<!-- trust:end -->

## Tweepy alternative for Python

Tweepy calls the official X API, which needs a developer account & bearer token.
This Python SDK reads public tweets & public X (Twitter) data. It needs only an Xquik API key.
Replace Tweepy's `search_recent_tweets` with 1 SDK call.

```python
# Tweepy: client.search_recent_tweets(query="from:NASA", max_results=10)
response = client.x.tweets.search(q="from:NASA", limit=10)
```

## Replace snscrape for Twitter search

Use this snscrape alternative to replace `TwitterSearchScraper` with 1 Python SDK call.
Pass the same X (Twitter) search operators & get typed tweets.

```python
# snscrape: TwitterSearchScraper("from:NASA since:2026-10-01").get_items()
response = client.x.tweets.search(q="from:NASA since:2026-10-01", limit=25)
for tweet in response.tweets:
    print(tweet.id, tweet.text)
```

## Common Twitter & X tasks with the X (Twitter) API

| Task | REST route | Usage |
| --- | --- | --- |
| Search tweets without the X API | `GET /x/tweets/search` | Use keyword or advanced operator queries. |
| Read an X profile timeline | `GET /x/users/{id}/tweets` | Pass the cursor to read the next page. |
| Scrape Twitter followers | `GET /x/users/{id}/followers` | Use an extraction for complete datasets. |
| Scrape following accounts | `GET /x/users/{id}/following` | Use an extraction for complete datasets. |
| Read a home timeline | `GET /x/timeline` | Connect an X account first. |
| Export large X datasets | `POST /extractions` | Poll status, then download results. |
| Run Twitter giveaway draws | `POST /draws` | Pick winners from post replies. |
| Download or upload X (Twitter) media | `/x/media/*` | Use typed file helpers. |
| Monitor X (Twitter) accounts | `POST /monitors` | Deliver signed HMAC X (Twitter) webhooks. |
| Post or reply | `POST /x/tweets` | Confirm the account & payload. |

## AI agent workflows with MCP

Use the typed REST SDK in application code. Add `https://xquik.com/mcp` to MCP clients.
Follow the [MCP guide](https://docs.xquik.com/mcp/overview) for current authentication support.

## Guest wallet & MPP accountless access

Prepaid [Guest Wallets](https://docs.xquik.com/guides/guest-wallets) start at $10 with no signup.
Eligible public reads cost $0.00015 per result through the Bearer flow.
Pass the key through `bearer_token`, then check status or top up.

```python
import os
from x_twitter_scraper import XTwitterScraper

guest_client = XTwitterScraper(
    bearer_token=os.environ.get("X_TWITTER_SCRAPER_BEARER_TOKEN"),
)
wallet = guest_client.guest_wallets.retrieve_status()
```

Keep guest keys out of source code, URLs, and logs.
For per-call HTTP 402 reads with Tempo USDC, follow the [MPP quickstart](https://docs.xquik.com/mpp/quickstart).

## Async usage

Import `AsyncXTwitterScraper` and await each API call.

```python
import os
import asyncio
from x_twitter_scraper import AsyncXTwitterScraper

client = AsyncXTwitterScraper(
    api_key=os.environ.get("X_TWITTER_SCRAPER_API_KEY"),  # Optional. The client reads this variable.
)


async def main() -> None:
    response = await client.x.tweets.search(
        q="from:elonmusk",
        limit=10,
    )


asyncio.run(main())
```

Both clients expose the same resources and methods.

### Use aiohttp instead of httpx

The async client uses `httpx` by default. Install `aiohttp` for an alternative backend.

```sh
pip install x_twitter_scraper[aiohttp]
```

Select it with `http_client=DefaultAioHttpClient()`.

```python
import os
import asyncio
from x_twitter_scraper import DefaultAioHttpClient
from x_twitter_scraper import AsyncXTwitterScraper


async def main() -> None:
    async with AsyncXTwitterScraper(
        api_key=os.environ.get("X_TWITTER_SCRAPER_API_KEY"),  # Optional. The client reads this variable.
        http_client=DefaultAioHttpClient(),
    ) as client:
        response = await client.x.tweets.search(
            q="from:elonmusk",
            limit=10,
        )


asyncio.run(main())
```

## Using types

Nested request parameters use [TypedDicts](https://docs.python.org/3/library/typing.html#typing.TypedDict).
Responses use [Pydantic models](https://docs.pydantic.dev) with these helpers.

- Serialize to JSON with `model.to_json()`.
- Convert to a dictionary with `model.to_dict()`.

Set `python.analysis.typeCheckingMode` to `basic` in VS Code to catch type errors.

## File uploads

Pass uploads as `bytes`, a [`PathLike`](https://docs.python.org/3/library/os.html#os.PathLike), or `(filename, contents, media_type)`.

```python
import httpx
from x_twitter_scraper import XTwitterScraper

client = XTwitterScraper()

image = httpx.get("https://xquik.com/logo.png").content

client.x.media.upload(
    account="@elonmusk",
    file=("logo.png", image, "image/png"),
    idempotency_key="upload-2026-10-15",
)
```

The async client shares this interface & reads `PathLike` content asynchronously.

## Handling errors

Connection failures raise an `APIConnectionError` subclass.
Non-2xx responses raise an `APIStatusError` subclass with `status_code` and `response`.
Every SDK error inherits from `APIError`.

```python
import x_twitter_scraper
from x_twitter_scraper import XTwitterScraper

client = XTwitterScraper()

try:
    client.x.tweets.search(
        q="from:elonmusk",
        limit=10,
    )
except x_twitter_scraper.APIConnectionError as e:
    print("Could not reach the server. Check the connection.")
    print(e.__cause__)  # Underlying httpx exception.
except x_twitter_scraper.RateLimitError as e:
    print("Rate limited. Retry later.")
except x_twitter_scraper.APIStatusError as e:
    print("Server returned a non-2xx status.")
    print(e.status_code)
    print(e.response)
```

The SDK uses these error classes.

| Status code | Error type                 |
| ----------- | -------------------------- |
| 400         | `BadRequestError`          |
| 401         | `AuthenticationError`      |
| 403         | `PermissionDeniedError`    |
| 404         | `NotFoundError`            |
| 409         | `ConflictError`            |
| 422         | `UnprocessableEntityError` |
| 429         | `RateLimitError`           |
| >=500       | `InternalServerError`      |
| N/A         | `APIConnectionError`       |

### Retries

The SDK retries connection errors and HTTP 408, 409, 429, and 5xx responses.
It uses exponential backoff and attempts 2 retries by default.

Pass `max_retries` to change or disable retries.
Configure it on the client or on 1 request through `with_options`.

```python
from x_twitter_scraper import XTwitterScraper

client = XTwitterScraper(
    max_retries=0,
)

client.with_options(max_retries=5).x.tweets.search(
    q="from:elonmusk",
    limit=10,
)
```

### Timeouts

Requests time out after 80 seconds, & connections after 5 seconds.
Pass a float or [`httpx.Timeout`](https://www.python-httpx.org/advanced/timeouts/#fine-tuning-the-configuration) to `timeout`.
Configure it on the client or on 1 request through `with_options`.

```python
import httpx
from x_twitter_scraper import XTwitterScraper

client = XTwitterScraper(
    timeout=20.0,
)

client = XTwitterScraper(
    timeout=httpx.Timeout(60.0, read=5.0, write=10.0, connect=2.0),
)

client.with_options(timeout=5.0).x.tweets.search(
    q="from:elonmusk",
    limit=10,
)
```

Timeouts raise `APITimeoutError`.

Timed-out requests follow the [default retry policy](#retries).

## Advanced

### Logging

The SDK uses Python's [`logging`](https://docs.python.org/3/library/logging.html) module.
Set `X_TWITTER_SCRAPER_LOG` to `info` to enable logs.

```shell
export X_TWITTER_SCRAPER_LOG=info
```

Use `debug` for request and response details.

### Distinguishing `None`, `null` & missing fields

Both missing and explicit `null` response fields map to `None`.
Check `.model_fields_set` to distinguish them.

```py
response = client.x.tweets.search(q="from:NASA", limit=1)
tweet = response.tweets[0]

if tweet.community_note is None:
    if "community_note" not in tweet.model_fields_set:
        print('The response omitted "community_note".')
    else:
        print('The response set "community_note" to null.')
```

### Accessing raw response data

Prefix a method with `.with_raw_response.` to access the raw response.

```py
from x_twitter_scraper import XTwitterScraper

client = XTwitterScraper()
response = client.x.tweets.with_raw_response.search(
    q="from:elonmusk",
    limit=10,
)
print(response.headers.get("X-My-Header"))

tweet = response.parse()  # Parse the regular x.tweets.search() result.
print(tweet.has_next_page)
```

Sync methods return [`APIResponse`](https://github.com/Xquik-dev/x-twitter-scraper-python/blob/main/src/x_twitter_scraper/_response.py).
Async methods return `AsyncAPIResponse` with awaitable content readers.

#### `.with_streaming_response`

The raw-response interface reads the complete body when you make the request.
Use `.with_streaming_response` and a context manager to read it on demand.
Call `.read()`, `.text()`, `.json()`, an iterator, or `.parse()`.
The async client provides async versions of these methods.

```python
with client.x.tweets.with_streaming_response.search(
    q="from:elonmusk",
    limit=10,
) as response:
    print(response.headers.get("X-My-Header"))

    for line in response.iter_lines():
        print(line)
```

The context manager always closes the response.

### Making custom or undocumented requests

The SDK types every documented endpoint, parameter, and response property.
Use its lower-level methods for undocumented API features.

#### Undocumented endpoints

Use `client.get`, `client.post`, or another HTTP method for undocumented endpoints.
Client options, including retries, apply to these requests.

```py
import httpx

response = client.get(
    "/x/tweets/search",
    cast_to=httpx.Response,
    options={"params": {"q": "from:NASA", "limit": 1}},
)

print(response.headers.get("content-type"))
```

#### Undocumented request parameters

Pass extra values through `extra_query`, `extra_body`, or `extra_headers`.

#### Undocumented response properties

Read an extra field through `response.unknown_prop`.
Use [`response.model_extra`](https://docs.pydantic.dev/latest/api/base_model/#pydantic.BaseModel.model_extra) to get every extra field as a dictionary.

### Configuring the HTTP client

Replace the [httpx client](https://www.python-httpx.org/api/#client) to configure these options.

- [Proxies](https://www.python-httpx.org/advanced/proxies/)
- Custom [transports](https://www.python-httpx.org/advanced/transports/)
- Other [advanced](https://www.python-httpx.org/advanced/clients/) client features

```python
import httpx
from x_twitter_scraper import XTwitterScraper, DefaultHttpxClient

client = XTwitterScraper(
    # Or use the `X_TWITTER_SCRAPER_BASE_URL` env var
    base_url="http://my.test.server.example.com:8083",
    http_client=DefaultHttpxClient(
        proxy="http://my.test.proxy.example.com",
        transport=httpx.HTTPTransport(local_address="0.0.0.0"),
    ),
)
```

Use `with_options()` to replace it for 1 request.

```python
from x_twitter_scraper import DefaultHttpxClient

client.with_options(http_client=DefaultHttpxClient(timeout=30.0)).x.tweets.search(
    q="from:NASA",
    limit=10,
)
```

### Managing HTTP resources

Garbage collection closes the client's HTTP connections.
Call `.close()` or use a context manager to close them earlier.

```py
from x_twitter_scraper import XTwitterScraper

with XTwitterScraper() as client:
    # Make requests here.
    ...

# The HTTP client is closed.
```

## Versioning

This package follows [SemVer](https://semver.org/spec/v2.0.0.html) with these exceptions.

1. Static type changes that preserve runtime behavior.
2. Changes to undocumented internals that stay public.
3. Changes unlikely to affect normal use.

Open an [issue](https://github.com/Xquik-dev/x-twitter-scraper-python/issues) with questions, bugs or suggestions.

### Determining the installed version

If new features are missing, Python may still load an older package.
Check the runtime version.

```py
import x_twitter_scraper

print(x_twitter_scraper.__version__)
```

## Questions

### Do I need an X (Twitter) developer account?

No. Public reads need no connected X account, only an Xquik API key.
X account writes and private reads need a connected X account.
Private reads include bookmarks, notifications, home timeline & DM history.
Manage connected accounts in the [Xquik dashboard](https://dashboard.xquik.com/en/x-accounts).

### Is this the official X API?

No. Xquik runs an independent X (Twitter) API alternative and Xquik REST API.
This SDK calls that API & tweet scraper, not the official X API.

### How does Xquik X (Twitter) API pricing work?

Xquik charges only for delivered, unique, filter-matching results.
Monthly plans start from $20, with up to 20% volume discounts.
X (Twitter) API pay-as-you-go top-ups start from a $10 minimum.
Most reads cost 1 credit, or $0.00015 on top-ups.
Articles cost 5 credits, and analyzed posts cost 2 credits.
Active monitors cost 30 credits per active monitor-hour.
X sign-in costs 10 credits.
See [X (Twitter) API pricing](https://docs.xquik.com/guides/billing) or [billing](https://dashboard.xquik.com/en/billing) for live X (Twitter) API cost.

### What are the X (Twitter) API rate limits?

Xquik enforces 3 standard X (Twitter) API rate limit windows per account.
Reads allow 500 requests per second.
Xquik changes allow 6,000 requests per 60 seconds.
Connected X (Twitter) actions allow 120 requests per 60 seconds.
Read the [X (Twitter) API rate limit guide](https://docs.xquik.com/guides/rate-limits) for 429 recovery.

## More Xquik tools

- [X (Twitter) scraper API & X (Twitter) MCP server](https://github.com/Xquik-dev/x-twitter-scraper) with REST, MCP & Skill setup.
- X (Twitter) API SDKs for [TypeScript](https://github.com/Xquik-dev/x-twitter-scraper-typescript), [Go](https://github.com/Xquik-dev/x-twitter-scraper-go), [Ruby](https://github.com/Xquik-dev/x-twitter-scraper-ruby) & [Java](https://github.com/Xquik-dev/x-twitter-scraper-java).
- More X (Twitter) API SDKs for [Kotlin](https://github.com/Xquik-dev/x-twitter-scraper-kotlin), [C#](https://github.com/Xquik-dev/x-twitter-scraper-csharp) & [PHP](https://github.com/Xquik-dev/x-twitter-scraper-php).
- [Twitter CLI & X (Twitter) CLI](https://github.com/Xquik-dev/x-twitter-scraper-cli) for terminal workflows.
- [Twitter advanced search operators](https://github.com/Xquik-dev/x-twitter-advanced-search) with tested examples.
- Twitter agent plugins for [OpenClaw](https://github.com/Xquik-dev/tweetclaw) & [Hermes Agent](https://github.com/Xquik-dev/hermes-tweet).
- Twitter integrations for [n8n](https://github.com/Xquik-dev/n8n-nodes-xquik), [Prefect](https://github.com/Xquik-dev/prefect-xquik), [Haystack](https://github.com/Xquik-dev/xquik-haystack) & [Paperclip](https://github.com/Xquik-dev/paperclip-plugin-xquik).
- More Twitter integrations for [Terraform](https://github.com/Xquik-dev/terraform-provider-x-twitter-scraper), [Convex](https://github.com/Xquik-dev/xquik-convex), [Supabase](https://github.com/Xquik-dev/xquik-supabase) & [Strapi](https://github.com/Xquik-dev/strapi-plugin-xquik).
- X (Twitter) MCP for [AI agents](https://github.com/Xquik-dev/xquik-mcp), [VS Code](https://github.com/Xquik-dev/xquik-vscode) & [Raycast](https://github.com/Xquik-dev/xquik-raycast).
- [Xquik X API & Twitter scraper](https://xquik.com), [X (Twitter) API docs](https://docs.xquik.com/api-reference/overview) & [docs source](https://github.com/Xquik-dev/xquik-docs).
- [Xquik docs](https://docs.xquik.com), [Xquik llms.txt](https://xquik.com/llms.txt) & [docs llms.txt](https://docs.xquik.com/llms.txt) for AI agents.

## Help & contributing

- Report vulnerabilities through the [security policy](SECURITY.md).
- Ask usage questions through the [organization support policy](https://github.com/Xquik-dev/.github/blob/main/SUPPORT.md).
- Read the [contribution guide](CONTRIBUTING.md) & [governance policy](GOVERNANCE.md).
- Read the [OpenSSF evidence](OPENSSF.md) & [citation metadata](CITATION.cff).

Xquik is an independent third-party service. Not affiliated with X Corp. "Twitter" and "X" are trademarks of X Corp.
