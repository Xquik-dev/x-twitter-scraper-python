# X (Twitter) API Python SDK & Twitter Scraper by Xquik

[![Framer builds a tweet ticker with Xquik](https://img.youtube.com/vi/4UOSpoOoC3Y/maxresdefault.jpg)](https://youtu.be/4UOSpoOoC3Y?t=367)

[Watch Framer build a tweet ticker with Xquik, from 6:07](https://youtu.be/4UOSpoOoC3Y?t=367).

This X (Twitter) API Python SDK calls the Xquik X (Twitter) REST API.
It is a typed Python client for the Xquik X (Twitter) data API.
Use this Python X (Twitter) scraper to scrape tweets and posts & export Twitter followers.
Read tweets, profiles, followers & trends as typed Pydantic models.
Monitor X (Twitter) account updates & receive X (Twitter) webhook events.
Run tweet scraper jobs, bulk follower exports, and Twitter automation from scripts or services.
Sync & async clients share every method.
Pay-as-you-go reads cost USD 0.00015 per unique, delivered, filter-matching result, and Business plans drop that rate to USD 0.00012.
Empty searches, failed requests, duplicates, and filtered rows cost 0 credits.
Xquik offers no free tier on xquik.com or on marketplaces such as Apify Store and RapidAPI.
Public reads and search run on Xquik's own infrastructure with no X (Twitter) developer account or connected X account.
Connected X accounts serve only posting and write actions.

Xquik is the world's fastest and cheapest X (Twitter) scraper service with the most complete X (Twitter) data.
Most other Apify Actors charge before filtering or deduplication.
Xquik charges only for delivered, unique, filter-matching results & never pads rows.
Xquik is independent & not affiliated with X Corp.

<!-- trust:win:start -->

The Xquik REST API read 45 tweets per second on 2026-10-15. That cost $0.00015 per tweet. The fastest of 4 rival Actors read 12.5 per second. The cheapest cost $0.000173 per tweet. [Compare each run](https://xquik.com/en/benchmarks#benchmark-x-tweet-scraper). Most rival Actors charge before they filter or drop repeats. Xquik charges only for delivered, unique, filter-matching results.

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

- 4,900+ downloads of x-twitter-scraper on PyPI ([source](https://pypistats.org/packages/x-twitter-scraper)) <!-- trust:pypi-x-twitter-scraper 4908 -->
- 24.2 s p99 REST server read time over 7 days, failures included ([source](https://xquik.com/en/benchmarks#speed)) <!-- trust:rest-p99 24197 -->
- This repo meets the OpenSSF Best Practices passing criteria ([source](https://www.bestpractices.dev/projects/13738)) <!-- trust:openssf-x-twitter-scraper-python 1 -->

Checked on 2026-12-28. See each number with its date & source on [xquik.com/en/benchmarks](https://xquik.com/en/benchmarks) or as [JSON](https://xquik.com/trust.json).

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

## Migrate from TwitterAPI.io in Python

TwitterAPI.io permanently discontinued its API service on 2026-12-19 and now returns HTTP `410` (`service_discontinued`).
Migrate Python pipelines to Xquik with the same `x-api-key` authentication model and the same `has_next_page`, `next_cursor`, and `cursor` pagination loop.
Pay-as-you-go reads cost USD 0.00015 per unique, delivered, filter-matching result.
Empty searches, failed requests, and filtered rows cost 0 credits.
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

## Common Twitter & X tasks with the X (Twitter) API

| Task | REST route | Usage |
| --- | --- | --- |
| Search tweets without the X API | `GET /x/tweets/search` | Call `client.x.tweets.search(q=..., limit=20)` with keyword or operator queries. |
| Look up a single post | `GET /x/tweets/{id}` | Works with an API key, Guest Wallet, or direct MPP HTTP 402. |
| Read an X profile timeline | `GET /x/users/{id}/tweets` | Call `client.x.users.retrieve_tweets(id, page_size=20)` and pass `cursor`. |
| Scrape Twitter followers | `GET /x/users/{id}/followers` | Call `client.x.users.retrieve_followers(id, page_size=20)` or run an extraction. |
| Scrape following accounts | `GET /x/users/{id}/following` | Call `client.x.users.retrieve_following(id, page_size=20)` or run an extraction. |
| Export large X datasets | `POST /extractions` | Poll status, then download CSV, JSON, or XLSX results. |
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
Codex connects at `https://xquik.com/mcp` with `XQUIK_API_KEY` only, without OAuth 2.1.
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

### Do I need an X (Twitter) developer account?

No. Public reads and search run on Xquik's own infrastructure with no X (Twitter) developer account or connected X account.
Use an Xquik API key or a prepaid Guest Wallet for public reads.
Connected X accounts serve only posting and write actions.
Manage connected accounts in the [Xquik dashboard](https://dashboard.xquik.com/en/x-accounts).

### Is this the official X API?

No. Xquik runs an independent X (Twitter) API alternative and Xquik REST API.
This SDK calls that API & tweet scraper, not the official X API.

### How does Xquik X (Twitter) API pricing work?

Xquik is the cheapest X (Twitter) API and scraper per unique, delivered, filter-matching result.
Empty searches, failed calls, retries, duplicates, and non-matching filtered rows cost 0 credits.
Xquik offers no free tier on xquik.com or on marketplaces such as Apify Store and RapidAPI.
Hosted Apify Actors require a paid Apify plan.

| Plan or option | Price | Included credits | Effective read rate |
| --- | --- | --- | --- |
| Pay-as-you-go top-up | From USD 10 | 66,666 credits per USD 10 | USD 0.00015 per result (USD 0.15 per 1,000), credits never expire |
| Starter | USD 20 a month | 140,000 credits | USD 0.000143 per result (USD 0.143 per 1,000, saves 4% versus PAYG), unused credits carry over |
| Pro | USD 99 a month | 770,000 credits | USD 0.000129 per result (USD 0.129 per 1,000, saves 14% versus PAYG), unused credits carry over |
| Business | USD 199 a month | 1,670,000 credits (1.67M) | USD 0.000119 per result (USD 0.119 per 1,000, saves 20% versus PAYG), unused credits carry over |

Standard public reads cost 1 credit per returned tweet, profile, or follower, or USD 0.00015 on pay-as-you-go top-ups.
Trend reads (`/x/trends`, `/trends`) cost 1 credit per request, however many trends they return, or USD 0.00015 per request on PAYG.
On 2026-12-07, the official X API listed USD 0.005 per post read and USD 0.01 per user read, compared with USD 0.00015 per result on Xquik pay-as-you-go top-ups.
Articles cost 5 credits, or USD 0.00075, and AI-analyzed posts cost 2 credits, or USD 0.0003.
Tweets and replies cost 30 credits, or USD 0.0045 on PAYG, and attached media adds 2 credits, or USD 0.0003, per started MB.
Direct messages, media uploads, and standard write actions cost 10 credits, or USD 0.0015 on PAYG.
X sign-in costs 10 credits when a write needs a fresh sign-in and is refunded if sign-in fails.
Active account and post monitors cost 40 credits per active monitor-hour, or USD 0.006 on PAYG, and active keyword monitors cost 60 credits per active monitor-hour, or USD 0.009 on PAYG, with webhooks included and unlimited monitor slots.
Account and keyword monitors check every second, and tweet monitors check every 2 to 4 seconds.
See [X (Twitter) API pricing](https://docs.xquik.com/guides/billing) or [billing](https://dashboard.xquik.com/en/billing) for live X (Twitter) API cost.

### What are the X (Twitter) API rate limits?

Xquik enforces 3 standard X (Twitter) API rate limit windows per account.
Reads allow 500 requests per second.
Xquik changes allow 6,000 requests per 60 seconds.
Connected X (Twitter) write actions allow 120 requests per 60 seconds.
Read the [X (Twitter) API rate limit guide](https://docs.xquik.com/guides/rate-limits) for 429 recovery.

## Create a support ticket

Report bugs, unexpected results, missing fields, slow requests, or feature requests through MCP or `POST /api/v1/support/tickets` with a full-access Xquik API key.
Get the user's approval before sending a report or reading private replies.
Send a short `subject` of 1 to 500 characters and a detailed `body` of 1 to 10,000 characters (`content` in the Python SDK).
Include the endpoint, MCP tool, or Actor, sanitized inputs, HTTP status, error code, and the `x-request-id` response header.
Remove API keys, credentials, cookies, and private data first.

Generate 1 random UUID v4 `Idempotency-Key` per ticket or reply, and reuse it only when retrying identical text and attachments.
Never log the key or put it in the ticket body. MCP sets this header automatically.
If a ticket submission times out, check `client.support.tickets.list()` (`GET /api/v1/support/tickets`) before retrying with a new key.
Save `public_id` (`publicId` on the wire) to check replies with `GET /api/v1/support/tickets/{id}` and follow up with `POST /api/v1/support/tickets/{id}/messages`.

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
