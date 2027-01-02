# X (Twitter) API Python SDK and Twitter scraper

Use this typed Python SDK for the X (Twitter) API to search tweets and posts, read profiles and timelines, export Twitter followers, and monitor accounts.
Public reads need no X developer account and no connected X account. Posting and other writes need a connected X account.

Install [x-twitter-scraper on PyPI](https://pypi.org/project/x-twitter-scraper/) on Python 3.10 or later.

```sh
pip install x_twitter_scraper
```

```python
from x_twitter_scraper import XTwitterScraper

client = XTwitterScraper()  # Reads X_TWITTER_SCRAPER_API_KEY
page = client.x.tweets.search(q="from:NASA", limit=10)
for tweet in page.tweets:
    print(tweet.id, tweet.text)
```

This output shows 1 line printed from `page.tweets`.

```text
2102761519985332442 Meet Messier 106, a spiral galaxy.
```

Sign up at [dashboard.xquik.com/en/signup](https://dashboard.xquik.com/en/signup), create a key at [dashboard.xquik.com/en/api-keys](https://dashboard.xquik.com/en/api-keys), and export `X_TWITTER_SCRAPER_API_KEY`.
Sync and async clients share every method and return typed Pydantic models.
Pay-as-you-go reads cost USD 0.00015 per unique, delivered, filter-matching result (USD 0.00012 on Business), empty or failed reads cost 0 credits, and there is no free tier on xquik.com or marketplaces.
Read the [Python SDK guide](https://docs.xquik.com/sdks/python), [API map](api.md), or [REST reference](https://docs.xquik.com/api-reference/overview).

## Tweepy alternative for Python

Tweepy calls the official X API, which needs a developer account and bearer token.
This Python SDK reads public tweets and public X (Twitter) data with 1 Xquik API key.
Replace Tweepy's `search_recent_tweets` with 1 SDK call.

```python
# Tweepy: client.search_recent_tweets(query="from:NASA", max_results=10)
response = client.x.tweets.search(q="from:NASA", limit=10)
```

## Replace snscrape for Twitter search

Use this snscrape alternative to replace `TwitterSearchScraper` with 1 Python SDK call.
Pass the same X (Twitter) search operators and get typed tweets.

```python
# snscrape: TwitterSearchScraper("from:NASA since:2026-10-01").get_items()
response = client.x.tweets.search(q="from:NASA since:2026-10-01", limit=25)
for tweet in response.tweets:
    print(tweet.id, tweet.text)
```

## Demo and benchmarks

[![Framer builds a tweet ticker with Xquik](https://img.youtube.com/vi/4UOSpoOoC3Y/maxresdefault.jpg)](https://youtu.be/4UOSpoOoC3Y?t=367)

[Watch Framer build a tweet ticker with Xquik, from 6:07](https://youtu.be/4UOSpoOoC3Y?t=367).

Xquik is the world's fastest and cheapest X (Twitter) scraper service with the most complete X (Twitter) data.
Most other Apify Actors charge before filtering or deduplication.
Xquik charges only for delivered, unique, filter-matching results and never pads rows.
Xquik is independent and not affiliated with X Corp.

<!-- trust:win:start -->

The Xquik REST API read 45 tweets per second on 2026-10-15. That cost $0.00015 per tweet. The fastest of 4 rival Actors read 12.5 per second. The cheapest cost $0.000173 per tweet. [Compare each run](https://xquik.com/en/benchmarks#benchmark-x-tweet-scraper). Most rival Actors charge before they filter or drop repeats. Xquik charges only for delivered, unique, filter-matching results.

<!-- trust:win:end -->

<!-- trust:start -->

## Benchmarks & usage

[![x-twitter-scraper downloads on PyPI](https://img.shields.io/endpoint?url=https%3A%2F%2Fxquik.com%2Fbadges%2Fpypi-x-twitter-scraper.json)](https://pypistats.org/packages/x-twitter-scraper)
[![X (Twitter) API p99 server read time](https://img.shields.io/endpoint?url=https%3A%2F%2Fxquik.com%2Fbadges%2Frest-p99.json)](https://xquik.com/en/benchmarks#speed)
[![OpenSSF Best Practices](https://www.bestpractices.dev/projects/13738/badge)](https://www.bestpractices.dev/projects/13738)

- 4,900+ downloads of x-twitter-scraper on PyPI ([source](https://pypistats.org/packages/x-twitter-scraper)) <!-- trust:pypi-x-twitter-scraper 4908 -->
- 24.2 s p99 REST server read time over 7 days, failures included ([source](https://xquik.com/en/benchmarks#speed)) <!-- trust:rest-p99 24197 -->
- This repo meets the OpenSSF Best Practices passing criteria ([source](https://www.bestpractices.dev/projects/13738)) <!-- trust:openssf-x-twitter-scraper-python 1 -->

Checked on 2026-12-28. See each number with its date & source on [xquik.com/en/benchmarks](https://xquik.com/en/benchmarks) or as [JSON](https://xquik.com/trust.json).

<!-- trust:end -->

## Migrate from TwitterAPI.io in Python

TwitterAPI.io permanently discontinued its API service on 2026-12-19 and now returns HTTP `410` (`service_discontinued`).
Migrate Python pipelines to Xquik with the same `x-api-key` authentication model and the same `has_next_page`, `next_cursor`, and `cursor` pagination loop.
Pay-as-you-go reads cost USD 0.00015 per unique, delivered, filter-matching result.
Empty searches, failed reads, and filtered rows cost 0 credits.
Public reads require no proxies, login cookies, or connected X accounts.

`client.x.tweets.search` takes `limit`.
Timeline, quote, thread, retweeter, list, community, reply, following, and follower reads such as `client.x.users.retrieve_tweets`, `client.x.users.retrieve_followers`, `client.x.users.retrieve_following`, and `client.x.tweets.get_replies` take `page_size`.

| Discontinued TwitterAPI.io route | Xquik Python SDK call | REST route |
| --- | --- | --- |
| `GET /twitter/tweet/advanced_search` | `client.x.tweets.search(q="from:NASA", query_type="Latest", limit=20)` | `GET /x/tweets/search` |
| `GET /twitter/tweets` | `client.x.tweets.retrieve(tweet_id)` | `GET /x/tweets/{id}` |
| `GET /twitter/tweet/replies` | `client.x.tweets.get_replies(tweet_id, page_size=20)` | `GET /x/tweets/{id}/replies` |
| `GET /twitter/user/info` | `client.x.users.retrieve(username)` | `GET /x/users/{id}` |
| `GET /twitter/user/last_tweets` | `client.x.users.retrieve_tweets(username, page_size=20)` | `GET /x/users/{id}/tweets` |
| `GET /twitter/user/followers` | `client.x.users.retrieve_followers(username, page_size=50)` | `GET /x/users/{id}/followers` |
| `GET /twitter/user/followings` | `client.x.users.retrieve_following(username, page_size=50)` | `GET /x/users/{id}/following` |
| `GET /twitter/trends` | `client.x.get_trends()` | `GET /x/trends` |
| `POST /twitter/create_tweet_v2` | `client.x.tweets.create(account="@handle", text="...", idempotency_key=str(uuid.uuid4()))` | `POST /x/tweets` |

```python
# TwitterAPI.io (discontinued 2026-12-19): GET /twitter/tweet/advanced_search
search_page = client.x.tweets.search(
    q="from:NASA",
    query_type="Latest",
    limit=20,
)

# TwitterAPI.io: GET /twitter/user/last_tweets
timeline_page = client.x.users.retrieve_tweets(
    "NASA",
    page_size=20,
)

# TwitterAPI.io: GET /twitter/user/followers
followers_page = client.x.users.retrieve_followers(
    "NASA",
    page_size=20,
)
```

Read the [TwitterAPI.io migration guide](https://docs.xquik.com/alternatives/twitterapi-io) for the full endpoint mapping.

## Python Twitter scraper tasks

| Task | REST route | Usage |
| --- | --- | --- |
| Search tweets without the X API | `GET /x/tweets/search` | Call `client.x.tweets.search(q=..., limit=20)` with keyword or operator queries. |
| Look up a single post | `GET /x/tweets/{id}` | Works with an API key, Guest Wallet, or direct MPP HTTP 402. |
| Read an X profile timeline | `GET /x/users/{id}/tweets` | Call `client.x.users.retrieve_tweets(id, page_size=20)` and pass `cursor`. |
| Scrape Twitter followers | `GET /x/users/{id}/followers` | Call `client.x.users.retrieve_followers(id, page_size=20)` or run an extraction. |
| Scrape following accounts | `GET /x/users/{id}/following` | Call `client.x.users.retrieve_following(id, page_size=20)` or run an extraction. |
| Export large X datasets | `POST /extractions` | Poll status, then download CSV, XLSX, JSON, HTML, Markdown, PDF, or TXT results. |
| Run Twitter giveaway draws | `POST /draws` | Pick winners from post replies. |
| Download or upload X (Twitter) media | `/x/media/*` | Use typed file helpers. |
| Monitor X (Twitter) accounts | `POST /monitors` | Deliver signed HMAC X (Twitter) webhooks. |
| Post or reply | `POST /x/tweets` | Requires a connected X account and an `Idempotency-Key`. |

## AI agent workflows with remote MCP

Use the typed REST SDK in application code, or connect AI agents to the hosted Streamable HTTP remote MCP server at `https://xquik.com/mcp`.
Code Mode exposes 4 tools (`docs`, `search`, `execute`, and `whoami`) by default.
Claude connects at `https://xquik.com/mcp?app=claude` and ChatGPT connects at `https://xquik.com/mcp?app=chatgpt` with OAuth 2.1.
Claude Code, Cursor, and Windsurf connect at `https://xquik.com/mcp` with OAuth 2.1 or `XQUIK_API_KEY`.
In Claude Code, run `claude mcp login xquik` or `/mcp` to complete OAuth 2.1 sign-in.
Codex connects at `https://xquik.com/mcp` with OAuth 2.1 or `XQUIK_API_KEY` as a fallback. In Codex, run `codex mcp add xquik --url https://xquik.com/mcp` and `codex mcp login xquik` to sign in.
For public documentation search, use the Docs MCP server at `https://docs.xquik.com/mcp`.
AI agents can report bugs or request features through MCP or `POST /api/v1/support/tickets` (`client.support.tickets.create`), documented under [Create a support ticket](#create-a-support-ticket).
Follow the [MCP guide](https://docs.xquik.com/mcp/overview) for setup details.

## Guest wallets & MPP accountless access

Prepaid [Guest Wallets](https://docs.xquik.com/guides/guest-wallets) fund USD 10 to USD 250 with no signup.
They cover eligible public reads, including tweet search (`GET /x/tweets/search`), user timelines, profiles, followers, replies, lists, communities, trends, articles, and the 6 POST analysis routes.
Standard reads cost 1 credit per result, or USD 0.00015.
Analyzed posts cost 2 credits, or USD 0.0003, and articles cost 5 credits, or USD 0.00075.

Confirm the USD amount with the user before creating a hosted checkout.
A `401` or `402` response never starts a checkout.
Generate a cryptographically random UUID v4 `Idempotency-Key` before creating a wallet checkout.

```sh
export GUEST_WALLET_IDEMPOTENCY_KEY="$(uuidgen | tr '[:upper:]' '[:lower:]')"
curl -fsS -X POST https://xquik.com/api/v1/guest-wallets \
  -H "Content-Type: application/json" \
  -H "Idempotency-Key: $GUEST_WALLET_IDEMPOTENCY_KEY" \
  -d '{"amount_minor": 1000, "currency": "usd"}'
```

Store `wallet.api_key` and `Idempotency-Key` as secrets and share only `wallet.checkout_url` with the user.
Poll `retrieve_status()` until `usable` is `True`.

```python
import os
import uuid
from x_twitter_scraper import XTwitterScraper

idempotency_key = os.environ.get("GUEST_WALLET_IDEMPOTENCY_KEY") or str(uuid.uuid4())
wallet = XTwitterScraper().guest_wallets.create(
    amount_minor=1000,
    currency="usd",
    idempotency_key=idempotency_key,
)

# After the user completes checkout, authenticate reads with bearer_token.
guest_client = XTwitterScraper(
    bearer_token=os.environ.get("X_TWITTER_SCRAPER_BEARER_TOKEN"),
)
status = guest_client.guest_wallets.retrieve_status()
if status.usable:
    page = guest_client.x.tweets.search(q="from:NASA", limit=10)
```

Keep `api_key` and `X_TWITTER_SCRAPER_API_KEY` unset on a Guest Wallet client.
When both credentials are set, the SDK sends both headers and the API reads `x-api-key` first.
Keep guest keys and creation `Idempotency-Key` values out of source code, URLs, and logs.

Direct MPP HTTP 402 with Tempo USDC covers only the 21 fixed-price `GET` operations marked with `x-payment-info` in `openapi.yaml`.
Those 21 routes cover single lookups such as `GET /x/tweets/{id}`, `GET /x/users/{id}`, `GET /x/followers/check`, `GET /x/articles/{tweetId}`, trends, community info and analytics, lists, broadcasts, spaces, sports games, tweet translation, and tweet embed.
Direct MPP HTTP 402 does not cover tweet search or user timelines.
Use a Guest Wallet or an Xquik API key for search and timelines, and follow the [MPP quickstart](https://docs.xquik.com/mpp/quickstart) for the 21 fixed-price `GET` routes.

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
import uuid
import httpx
from x_twitter_scraper import XTwitterScraper

client = XTwitterScraper()

response = httpx.get("https://xquik.com/logo.png")
response.raise_for_status()
image = response.content

client.x.media.upload(
    account="@elonmusk",
    file=("logo.png", image, "image/png"),
    idempotency_key=str(uuid.uuid4()),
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

Use `debug` to log request and response metadata on the SDK logger, including method, path, query parameter names, status, and header names. Values outside the built-in header list show as `***`, and bodies are omitted.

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

### How does this SDK differ from Tweepy?

Tweepy calls the official X API, which requires an X developer account and charges USD 0.005 per post read and USD 0.01 per user read (checked on `docs.x.com` on 2026-12-07).
This Python SDK calls Xquik's REST API at USD 0.00015 per unique, delivered, filter-matching result on pay-as-you-go credits, with sync and async Pydantic clients.

### Does snscrape still work for Twitter?

No. Public Twitter scraping in `JustAnotherArchivist/snscrape` broke after X changed guest search endpoints, the repository has had no commits since 2023-11-15, and GitHub issue #996 remained open on 2026-12-30.
Pass the same X (Twitter) search operators to `client.x.tweets.search(...)` instead.

### Do I need an X (Twitter) developer account or X API key?

No. Public reads need only an Xquik API key or a prepaid Guest Wallet.
Posting and other writes need a connected X account.
Manage connected accounts in the [Xquik dashboard](https://dashboard.xquik.com/en/x-accounts).

### How do I export Twitter followers to CSV in Python?

For large follower lists, call `client.extractions.run(tool_type="follower_explorer", ...)`, poll `client.extractions.retrieve(id)`, and download CSV with `client.extractions.export_results(id, format="csv")`.
For small pages, paginate `client.x.users.retrieve_followers(username, page_size=50)` and write the rows with Python's `csv` module.

### Does the SDK include an async Python client?

Yes. Import `AsyncXTwitterScraper` to await every sync resource and method on `httpx` by default, or install `pip install x_twitter_scraper[aiohttp]` and pass `http_client=DefaultAioHttpClient()`.

### Is this the official X API?

No. Xquik runs an independent X (Twitter) API alternative and Xquik REST API.
This SDK calls that API and tweet scraper, not the official X API.

### How does Xquik X (Twitter) API pricing work?

Xquik is the cheapest X (Twitter) API and scraper per unique, delivered, filter-matching result.
Empty searches, failed reads, duplicates, and non-matching filtered rows cost 0 credits.
Xquik offers no free tier on xquik.com or on marketplaces such as Apify Store and RapidAPI.
Hosted Apify Actors require a paid Apify plan.

| Plan or option | Price | Included credits | Effective read rate |
| --- | --- | --- | --- |
| Pay-as-you-go top-up | From USD 10 | 66,666 credits per USD 10 | USD 0.00015 per result (USD 0.15 per 1,000), credits never expire |
| Starter | USD 20 a month | 140,000 credits | USD 0.000143 per result (USD 0.143 per 1,000, saves 4% versus PAYG), unused credits carry over |
| Pro | USD 99 a month | 770,000 credits | USD 0.000129 per result (USD 0.129 per 1,000, saves 14% versus PAYG), unused credits carry over |
| Business | USD 199 a month | 1,670,000 credits (1.67M) | USD 0.00012 per result (USD 0.120 per 1,000, saves 20% versus PAYG), unused credits carry over |

Standard public reads cost 1 credit per returned tweet, profile, or follower (USD 0.00015 PAYG), and trend reads (`/x/trends`, `/trends`) cost 1 credit per request.
On 2026-12-07, the official X API listed USD 0.005 per post read and USD 0.01 per user read.
Articles cost 5 credits (USD 0.00075) and AI-analyzed posts cost 2 credits (USD 0.0003). Text tweets and replies cost 30 credits plus 2 credits per started media MB. DMs, media uploads, and standard writes cost 10 credits per completed write. Writes can require up to 2 fresh X sign-ins at 10 credits each. A failed sign-in is refunded, and failed writes cost 0 write credits. Completed sign-ins stay charged in `signInCredits` even if X refuses the write or the write fails.
Active account and post monitors cost 40 credits per active monitor-hour, or USD 0.006 on PAYG, and active keyword monitors cost 60 credits per active monitor-hour, or USD 0.009 on PAYG, with webhooks included and unlimited monitor slots.
Active account monitors check every 1 to 3 seconds for accounts that posted within 2 hours and about every 10 seconds for quieter accounts. Post monitors check every 2 to 4 seconds, and keyword searches can take an hour or more between checks.
See [X (Twitter) API pricing](https://docs.xquik.com/guides/billing) or [billing](https://dashboard.xquik.com/en/billing).

### What are the X (Twitter) API rate limits?

Standard X (Twitter) API read rate limits allow 500 GET, HEAD, and OPTIONS requests per second per account across all API keys.
Requests over the limit return HTTP `429` with a `Retry-After` header.
Read the [X (Twitter) API rate limit guide](https://docs.xquik.com/guides/rate-limits) for 429 recovery.

## Create a support ticket

After user approval, report bugs or feature requests through MCP or `POST /api/v1/support/tickets` with a full-access API key (`subject` 1 to 500 characters, `body` or Python `content` 1 to 10,000 characters).
Include the endpoint or tool, sanitized inputs, HTTP status, error code, and `x-request-id`, with all credentials removed.
Use 1 random UUID v4 `Idempotency-Key` per ticket or reply, and reuse it only on identical retries. MCP sets this key automatically. Check `client.support.tickets.list()` on timeout, and save `public_id` (`publicId` on the wire) to poll `GET /api/v1/support/tickets/{id}` or reply with `POST /api/v1/support/tickets/{id}/messages`.

```python
import uuid
from x_twitter_scraper import XTwitterScraper

client = XTwitterScraper()

ticket_key = str(uuid.uuid4())
ticket = client.support.tickets.create(
    subject="Unexpected search pagination end",
    content="GET /api/v1/x/tweets/search stopped early on page 2. x-request-id: req_example.",
    idempotency_key=ticket_key,
)

# Generate a new UUID for each reply and reuse it only on identical retries.
reply_key = str(uuid.uuid4())
client.support.tickets.reply(
    ticket.public_id,
    content="Adding the sanitized query parameters and timestamp.",
    idempotency_key=reply_key,
)
```

You can also submit a ticket directly over REST with `curl -fsS`.

```sh
ticket_key="$(uuidgen | tr '[:upper:]' '[:lower:]')"
curl -fsS -X POST https://xquik.com/api/v1/support/tickets \
  -H "x-api-key: ${X_TWITTER_SCRAPER_API_KEY}" \
  -H "Content-Type: application/json" \
  -H "Idempotency-Key: ${ticket_key}" \
  -d '{"subject":"Unexpected search pagination end","body":"GET /api/v1/x/tweets/search stopped early on page 2. x-request-id: req_example."}'
```

## More Xquik tools

- [X (Twitter) scraper API and MCP server](https://github.com/Xquik-dev/x-twitter-scraper)
- SDKs for [TypeScript](https://github.com/Xquik-dev/x-twitter-scraper-typescript), [Go](https://github.com/Xquik-dev/x-twitter-scraper-go), [Ruby](https://github.com/Xquik-dev/x-twitter-scraper-ruby), [Java](https://github.com/Xquik-dev/x-twitter-scraper-java), [Kotlin](https://github.com/Xquik-dev/x-twitter-scraper-kotlin), [C#](https://github.com/Xquik-dev/x-twitter-scraper-csharp), and [PHP](https://github.com/Xquik-dev/x-twitter-scraper-php)
- [Twitter CLI](https://github.com/Xquik-dev/x-twitter-scraper-cli), [Twitter advanced search operators](https://github.com/Xquik-dev/x-twitter-advanced-search), [OpenClaw plugin](https://github.com/Xquik-dev/tweetclaw), and [Hermes Agent plugin](https://github.com/Xquik-dev/hermes-tweet)
- Integrations for [n8n](https://github.com/Xquik-dev/n8n-nodes-xquik), [Prefect](https://github.com/Xquik-dev/prefect-xquik), [Haystack](https://github.com/Xquik-dev/xquik-haystack), [Paperclip](https://github.com/Xquik-dev/paperclip-plugin-xquik), [Terraform](https://github.com/Xquik-dev/terraform-provider-x-twitter-scraper), [Convex](https://github.com/Xquik-dev/xquik-convex), [Supabase](https://github.com/Xquik-dev/xquik-supabase), [Strapi](https://github.com/Xquik-dev/strapi-plugin-xquik), [MCP](https://github.com/Xquik-dev/x-twitter-mcp), [VS Code](https://github.com/Xquik-dev/xquik-vscode), and [Raycast](https://github.com/Xquik-dev/xquik-raycast)
- [Xquik home](https://xquik.com), [API docs](https://docs.xquik.com/api-reference/overview), [docs source](https://github.com/Xquik-dev/xquik-docs), [docs](https://docs.xquik.com), [xquik.com/llms.txt](https://xquik.com/llms.txt), and [docs.xquik.com/llms.txt](https://docs.xquik.com/llms.txt)

## Help & contributing

- Report vulnerabilities through the [security policy](SECURITY.md).
- Ask usage questions through the [organization support policy](https://github.com/Xquik-dev/.github/blob/main/SUPPORT.md).
- Read the [contribution guide](CONTRIBUTING.md) & [governance policy](GOVERNANCE.md).
- Read the [OpenSSF evidence](OPENSSF.md) & [citation metadata](CITATION.cff).

Xquik is an independent third-party service. Not affiliated with X Corp. "Twitter" and "X" are trademarks of X Corp.
