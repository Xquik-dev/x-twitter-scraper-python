# Changelog

## Unreleased

- `CreditTopupBalanceResponse` adds optional `grant_visible`, `max_poll_attempts`, `poll_after_seconds`, `status`, and `status_url` fields, and `CreditRetrieveTopupStatusResponse` adds optional `grant_visible`, `max_poll_attempts`, and `poll_after_seconds` fields. Each field defaults to `None` when omitted.
- Enable `Idempotency-Key` generation by default on all non-GET/HEAD/OPTIONS/TRACE requests in both sync and async clients using a plain 36-character lowercase UUID v4, reused across automatic retries while preserving any caller-supplied key.
- `client.draws.export`, `client.extractions.export_results`, and `client.activity.export` accept `format="html"` in both the sync and async clients. Each call returns an offline HTML table that opens in a browser.
- Added optional `manual_unlock_confirmed` argument to `client.x.accounts.reauth` in both sync and async clients. Send `True` on each attempt after resolving a `locked` or `challenge` hold on x.com. Reconnects still observe the 1-hour minimum cooldown (`429` with `retryAfterMs`), suspended accounts are unaffected, and omitting the argument keeps existing behavior.
- `client.x.tweets.translate` now returns `translation` as `None` when X has no translation or the post is already in that language. A new `message` says which, and both cost nothing. Existing code keeps running, while type checkers ask to handle `None` before reading `translation.text`.

## 0.23.1 (2026-12-24)

This patch release updates request-body handling on redirects to another scheme, host, or port, checks API keys when the client is built, and tightens debug log output. Debug logs show less than before. Bodies are gone, and most header and query values appear as `***`. In addition, an API key or bearer token containing a line break or another character that HTTP headers reject inside it raises `XTwitterScraperError` when the client is built rather than on the first request, while leading and trailing white space and line breaks are ignored.

- Leading and trailing whitespace and line breaks on an API key or bearer token are ignored, so keys read from files work. A line break or another character rejected by HTTP headers inside the value raises `XTwitterScraperError` when constructing the client, before any request is sent.
- Debug and info logs now emit structured HTTP metadata on the SDK logger while leaving the `httpx` logger alone. Header values appear for a fixed list including `content-type`, `retry-after`, and `x-request-id`, other header and query values show as `***`, bodies are omitted, and errors log exception types without changing raised exceptions.
- On a redirect to another scheme, host, or port, PUT, PATCH, and DELETE requests with a body raise `APIConnectionError` on HTTP 301, 307, and 308, and POST requests with a body raise `APIConnectionError` on HTTP 307 and 308, without sending the redirected request. HTTP 302 and 303 turn any request into a bodyless GET, HTTP 301 does so for POST, and redirects to the same address or requests without a body are followed as before. A client built with `DefaultHttpxClient(follow_redirects=False)` also raises `APIConnectionError` on these redirects instead of `APIStatusError`.

## 0.23.0 (2026-12-23)

This release adds webhook replay, compose writing steps, batch lookup gap fields, updated redirect header handling, and the API fields added since 0.22.0. Listed drafts now return `DraftDetail` with required `updated_at`, and keyword monitors now use `KeywordEventType` for `event_types`. Email challenges require `challenge_id`, and `client.compose.create` omits `next_step` on the five writing steps.

- Clients configured with a custom `base_url` or `X_TWITTER_SCRAPER_BASE_URL` starting with `http://xquik.com` or `https://www.xquik.com` must use `https://xquik.com/api/v1`. Requests sent to those addresses raise `AuthenticationError` (HTTP 401). The default base URL is not affected.
- `client.webhooks.replay` queues past events of an active signed HTTPS webhook within the last 30 days. Pass `from_`, `to`, `status` (`exhausted`, `delivered`, or `all`), and optional `event_types`. It returns `WebhookReplayResponse` with `queued`.
- `MembersFacepileCommunityMemberPreview` adds optional `username` for previewed Community members when X returns one.
- When following a redirect to a different address, default HTTP clients send the redirected request without the headers tied to the configured address, while redirects to the same address work as before. This applies to `DefaultHttpxClient`, `DefaultAsyncHttpxClient`, and `DefaultAioHttpClient`, while a plain `httpx.Client` or `httpx.AsyncClient` passed as `http_client` keeps httpx's default redirect behavior. The `aiohttp` extra now requires `httpx_aiohttp>=0.3.0`.
- `client.guest_wallets.retrieve_status` and `client.guest_wallets.topup` now accept `bearer_token` authentication in addition to `api_key`.
- `client.x.lists.retrieve_search`, `client.x.users.retrieve_lists` and `client.x.users.retrieve_list_memberships` add `has_gap`. It is `True` when a temporary failure kept the details of at least one returned List from loading, so some of its optional fields may be missing. Otherwise it is `None`.
- `client.x.tweets.list` adds `failed_ids`, the requested posts it failed to read, in request order. They cost nothing, so retry them. It is `None` when every post was read.
- `client.x.tweets.list` adds `unprocessed_ids`, the requested posts it skipped because your credits ran out, in request order. They cost nothing. Retry them after you add credits. It is `None` when your credits covered every post.
- `client.compose.create` adds `generate`, `reply`, `quote`, `humanize`, `thread` and `hooks`. Use `generate=True` with `compose` or `refine` to request drafts. Each result includes the credit charge and each draft includes its scores. Check the result type before reading `next_step`, which the five writing steps omit.
- Pass `page_budget_ms` to `client.x.tweets.list_top` to limit the time for one page.
- Email challenges now require `challenge_id`. Failed connection attempts can include `retry_after_ms`.
- Errors can name invalid parameters, required permissions & skipped post links. Structured errors include `reason` & `next_step` when available.
- Keyword monitors now use `KeywordEventType` instead of `EventType` for `event_types`. This covers `create`, `update` & the 4 keyword monitor responses. Replace `List[EventType]` with `List[KeywordEventType]`. Code that only reads the response can use `Sequence[EventType]`.
- `client.drafts.list` now returns each draft as a `DraftDetail` with `updated_at`. Since `list` is invariant, change `List[Draft]` annotations on `page.drafts` to `List[DraftDetail]` or `Sequence[Draft]`. Code that builds a listed draft by hand must set `updated_at`.
- `UserProfile` adds `work_experience`, listing public work history entries shown on an X profile with role details, dates, `company_image`, and `company_user`.
- The docs of the extraction results call say a page holds up to 10,000 results, as the API serves. They said 1,000.
- Every page with a next page adds `next_step`, which says how to get that page. A last page leaves it out. This covers the 59 page reads, such as `PaginatedTweets`, `PaginatedUsers`, `CommunityPage` and the 6 analysis answers.
- `Error` adds `next_step`, which says what to do next, and `ErrorCode` adds `invalid_language`, `invalid_league`, `invalid_game_id`, `unsupported_league` and `game_not_found`.
- `EventDetail` adds `author_id`, `author_username`, `post_id` and `post_url` on post monitor events, as `Event` does.
- Maintainer check scripts bound `cleanup_stop_children` by elapsed wall time instead of fixed poll counts so signal cleanup finishes within test timeouts on loaded machines.

## 0.22.0 (2026-11-24)

This release raises the default request timeout to 80 seconds and adds the fields the API added since 0.21.0. A football game's `rankings` is required, so code that builds a game by hand must set it.

- Requests now time out after 80 seconds by default, up from 60, since some API reads take longer than a minute to answer. Connections still time out after 5 seconds, and a `timeout` you pass works as before.
- A post adds `community_unavailable` when X shows no Community for it. Its `reason` is X's reason, as X writes it. Embedded posts carry it too.
- `client.x.sports.list_games` adds `rankings` to each game, the teams X ranks in its college football poll with their `rank`. It is empty when X ranks neither team, & for the NFL.

## 0.21.0 (2026-11-17)

This release lists your X connect links with the API key that made each one, and adds the analysis sources, the follower audit, the bookmark, block & mute writes, the monitor upsert and the fields the API added since 0.20.0. `AccountReauthResponse` is now the same union `client.x.accounts.create` returns, so check `status` before you read `x_username`. Several `Literal` types gain values, such as write records' `action`, `context_availability.media`, the replies stop reasons and the extraction tool types, so a `match` that lists every value needs a case for each. Code that builds response objects by hand must set the new required fields. `ExtractionJob` and the accepted `extractions.run` response gain `url`. A community `creator` always carries `verified`. The analysis answers gain `unprocessed_ids`. Media download items gain `poster_url` and `qualities`, and user insights samples gain `read`. `client.x.tweets.search` and the 3 user tweet reads can return a filtered page, which subclasses `PaginatedTweets`, so code typed for a plain page keeps working. When an answer fits no union variant exactly, it now parses into the first variant whose required fields it carries, so such an answer can read as a different class than in 0.20.0. A community's `creator` is now `CreatorUserProfile` or `CreatorUnionMember1`, so code that builds a community by hand with a plain `UserProfile` creator must switch. Each entry below names its change.

- A follow removal whose `reason` is `unavailable` adds `unavailable_reason`. `not_found` means the account no longer exists, and `suspended` means X suspended it.
- `client.x.users.retrieve_batch` adds `not_found_ids` & `suspended_ids`, and `client.x.users.retrieve_batch_tweets` adds those & `protected_ids`. They split `unavailable_ids` by X's answer.
- `client.x.account_connection_links.list` pages through your connect links, newest first, as `AccountConnectionLinkListResponse`. Pass `next_cursor` back as `cursor` while `has_more` is true. Each link's `api_key_id` shows which key made it, so you can find and revoke the links a leaked key made.
- `XAccountConnectionLink` & `AccountConnectionLinkCreateResponse` carry `api_key_id`, the API key that made the link, or `None` when a dashboard session made it. A link stops while that key is paused and ends once it's revoked.
- The 6 analysis methods take `thread_of`, `replies_by`, `media_by` & `liked_by`, which read 1 post's thread or 1 account's Replies tab, Media tab or likes, and `usernames`, `list_ids` & `queries`, which read several accounts, Lists or searches as 1 search.
- The 6 analysis answers add `unprocessed_ids`, the posts or texts the time ran out for. Send them again, and they cost nothing.
- A tweets or users page adds `end_reason`, present on a last page that X cut short. `stalled` means X returned no new results 2 times in a row, so the list may hold more.
- The 6 analysis methods take `topic` & `image_shows`. An AI check keeps only the posts about the topic, or whose photos show what you name, and the answer returns `topic_filter` or `image_filter` with the cutoff & counts.
- Follower, following, verified follower, list member and list follower pages add `window_complete`, present on the last page of an empty list whose profile counts 0 accounts in it.
- `client.x.bookmarks.list` & `client.x.get_home_timeline` take `page_size`, 1 to 100 items per page.
- `client.x.media.download` returns `no_media_tweet_ids`, the posts with no media to save, & `failed_tweet_ids`, the posts Xquik couldn't read. Neither is charged.
- When an answer fits no union variant exactly, it now reads as the first variant whose required fields it carries, before the looser match 0.20.0 used alone. A `client.x.accounts.create` answer with a `status` the SDK doesn't know read as `SanitizedXAccount` in 0.20.0 and now reads as the variant its fields fit.
- `client.x.media.download`, `client.x.tweets.list`, `client.x.users.retrieve_batch` and `client.x.users.retrieve_batch_tweets` no longer document a per-call limit, as the API sets none.
- The mentions read adds `own_threads="exclude"`, which with `replies="exclude"` also leaves out replies to the author's own posts, so the search skips every reply.
- A tweets page adds `hidden_timeline`, present on an empty last page when X shows the account's timeline to nobody, so the page doesn't mean the account posted nothing.
- A community's `creator` always carries `verified`, also when it is a full profile. The full profile is `CreatorUserProfile`, a `UserProfile` whose `verified` is required, so code that builds a community by hand must use it in place of `UserProfile`.
- Replies diagnostics add the `reported_held` stop reason, which a strategy returns once the read holds every reply X reports.
- `client.x.users.retrieve_batch_tweets` takes `page_size` up to 300 posts per user.
- `client.monitors.upsert_by_username` creates the monitor for an account, or updates it if it exists, so the same call twice still leaves 1 monitor. `created` says which one ran.
- `client.x.media.download` returns `unprocessed_tweet_ids`, the posts Xquik had no time to read, at no charge. Send them again.
- `sample` on user insights and follower audits returns `read`, the posts the read covered with reposts and the pinned post included. `posts` counts the ones the averages used, so it can be lower.
- The 25 write methods, such as `client.x.tweets.create` & `client.x.dm.send`, take `prefer`. `wait=50` asks for the answer within 50 seconds, and a write still running then answers 202 with a status link.
- `Error` returns `required_scope`, the scope an API key needs after `insufficient_scope`, and its code type lists the API's 11 newer error codes, such as `price_changed` & `x_community_creation_closed`.
- `client.x.users.retrieve_follower_audit` audits an account's newest followers. It gives each one a class, a score & its signals, and grades them A to F. Each follower read costs 1 credit, and the account's engagement adds 1.
- The 6 `x.analysis` methods take `images` in `analysis`. The AI reads up to 4 images per post at no extra cost, and `False` keeps it to the text.
- `context_availability.media` returns `images` when the AI read the post's images.
- `ExtractionJob` and the accepted `extractions.run` response return `url`, the job's dashboard page with every row as a file.
- `client.x.tweets.bookmark.create` & `delete` add & remove a bookmark through a connected X account. Only that account sees its bookmarks.
- `client.x.users.block.create` & `delete` block & unblock a user. A block removes follows both ways, and an unblock doesn't restore them.
- `client.x.users.mute.create` & `delete` mute & unmute a user. X doesn't tell the muted user.
- Write records' `action` gains `bookmark`, `unbookmark`, `block`, `unblock`, `mute` & `unmute`. A `match` that lists every action needs a case for each.
- Monitor follow events return `follow_kind`, which says why a removed account is back, as `refollow` or `return`.
- Media download items return `poster_url`, a video's cover image, & `qualities`, its MP4 sizes. Code that builds an item by hand must set both.
- Article reads return `unknown_counts`, the counts X did not send, so each 0 means unknown.
- Extraction results return `is_deleted` with `output_preset="flat"` on a post its author deleted after Xquik saw it.
- `client.x.users.retrieve_insights` and `retrieve_shadowban` take `limit`, the recent posts to read.
- Extraction tool types gain `user_affiliates`.
- Extraction results return `quoted_media`, `quoted_post`, `quoted_possibly_sensitive` & `possibly_sensitive` with `output_preset="flat"`.
- `PostMonitor.author_affiliate` returns the organization badge X shows beside the author's name.
- `monitors.posts.create` takes `is_active`. Send `False` to create the monitor paused.
- `q` is optional on `client.x.tweets.search` when `from_user`, `keywords` or another field forms the search.
- `client.x.tweets.search`, `client.x.users.retrieve_tweets`, `retrieve_replies` & `retrieve_media` take `topic` & `image_shows`. An AI check keeps only the posts about the topic, or whose photos show what you name.
- A filtered page returns `TopicFilteredTweets` or `ImageFilteredTweets`, with each post's `topic_score` or `image_score` and a `topic_filter` or `image_filter` that states the cutoff & counts. Both subclass `PaginatedTweets`, so code typed for a plain page keeps working.
- `extractions.run` & `estimate_cost` take `topic` or `image_shows`, and `ExtractionJob` returns `topic_filter` or `image_filter`.
- `client.x.media.download` takes `image_shows` to save only the posts whose photos show it, and returns `image_filter`.
- `client.x.account_connection_links.create` makes a link to a page Xquik hosts, where a person connects an X account with no Xquik signup. `retrieve` reads the link & its status, and `delete` revokes it. Treat `url` as a secret, since it holds the token.
- `client.x.accounts.create` & `reauth` take `connection_attempt_id`, an ID you generate to read the attempt's status even if the response never reaches you. A finished attempt returns `account_id`.
- `client.x.accounts.reauth` now returns the same 3 answers as `create`, so `AccountReauthResponse` is that union. A sign-in still running or waiting on an email code no longer reads as an active account, so check `status` before you read `x_username`.
- `client.x.tweets.create` takes `media_ids`, the IDs that `client.x.media.upload` returns. Send `media` or `media_ids`, not both.
- `ErrorCode` gains `media_not_uploaded`.

## 0.20.0 (2026-11-04)

This release adds the activity log, the shadowban check, the game roster, player props & posts reads, and the fields the API added since 0.19.0. Code written for 0.19.0 keeps working.

- `client.activity.list` returns the account's activity rows as `ActivityLogRow`, and `client.activity.retrieve` returns 1 full record as `ActivityRecord`.
- `client.activity.export` downloads the same rows as a CSV, Excel, JSON, Markdown, PDF or text file.
- `client.x.users.retrieve_shadowban` runs 9 checks on 1 account, for search, suggestions, replies, a reply lock, its timeline, engagement, the sensitive flag & withheld countries. It returns `ShadowbanReport` with each check, `overall` & `checked_at`.
- `client.x.sports` adds `retrieve_roster`, `retrieve_player_props` & `list_posts`. `SportsTeam` adds `recent_games`, and each player's X account adds `protected`, `super_follow_eligible` & `label_type`.
- Posts & embedded posts return `live_event_context`, the live event a post belongs to, and `unknown_fields`, the fields X did not send. `reaction_context.reacted_to_post` holds the post a reaction refers to.
- Media return `edited_with_native_editor`, and affiliation labels return `auxiliary_labels`.
- Post monitors return `author_avatar_url`, `author_verified`, the post's `media` and the `baseline` counts.
- `credits.topup_balance` takes `currency` & `return_path`, and `subscribe.create` takes `currency`. Both return the currency charged, and top-ups return the amount charged. `Currency` lists the 32 codes Xquik charges in.
- `events.stream` takes `look_back` & `include`, and `account.update_locale` takes `ja`, `ko` & `zh`.
- Media downloads return the saved gallery `items`, replies return `unreached_replies` and flat extraction rows return `verified_type`.
- `extractions.export_results` takes `compare` & `change` to keep only the rows that differ from another run. It also takes `has_website`, `location`, `joined_since`, `joined_until`, `hide_inactive` & `hide_fake` to filter accounts.
- `extractions.run`, `extractions.estimate_cost` & `x.tweets.search` take `text_only_terms`, which matches words outside the author's name and username.
- `radar.retrieve_trending_topics` returns `sentiment` & `windows` in a Reddit item's `metadata`, and `x.users.retrieve_insights` returns `median_views`.

## 0.19.0 (2026-10-23)

This release adds a game's audience read and each team's season record. Code written for 0.18.0 keeps working.

- `client.x.sports.retrieve_audience` returns a game's live viewers, fan picks per team & the game chat's state as `SportsGameAudience`.
- `SportsTeam` adds `record`, the team's wins, losses & ties this season. X sends it only in college football games.

## 0.18.0 (2026-10-23)

This release adds post monitors, NFL & college football reads and every API error code. Code written for 0.17.0 keeps working, and no method, type or parameter is removed.

- `client.monitors.posts` adds post monitors with `create`, `retrieve`, `update`, `list`, `delete` and the hourly `retrieve_metrics`.
- Events carry `post_id`, `post_url`, `author_id` and `author_username` for post events, and `client.events.list` filters by `post_monitor_id`.
- `client.x.sports` adds the NFL & college football reads `list_games`, `retrieve_scoreboard`, `retrieve_box_score` and `retrieve_plays`.
- `Error` accepts the 7 codes the API added, `contributor_not_found`, `invalid_contributor_alias`, `invalid_news_id`, `news_not_found`, `session_required`, `topup_in_progress` and `x_video_too_large`.
- `ErrorCode` lists every code that `Error` accepts.

## 0.17.0 (2026-10-22)

This release adds the Community analytics read and the post fields the API added since 0.16.0. Code written for 0.16.0 keeps working, and no method, type or parameter is removed.

### New reads and fields

- `x.communities.retrieve_analytics` returns `CommunityAnalytics` with 5 metrics, each a `count` and a `change_percent`.
- Posts and embedded posts return `soft_intervention`, the label X shows under a post whose reach it limits. `SoftIntervention` holds the label's kind, its text and links, and the page that explains it.
- Posts and embedded posts name the counts X did not send in `unknown_counts`. Each of those counts reads 0, so treat it as unknown.
- Embedded parent, quoted and retweeted posts carry every tweet field and the author.
- User profiles and tweet users return optional `override_verified_year` in `identity_verification`, the year X shows as the start of verification in place of `verified_since_msec`.
- Bulk retry can target specific accounts with `accountIds`.

### Requests

- Every request sends `X-Xquik-SDK: python` beside the platform headers it already sends.

### Maintenance

- The lock file moves aiohttp to 3.14.5, certifi to 2026.10.19 and yarl to 1.25.1, past their published advisories.
- The check scripts remove their temp dirs on every exit, including a failed step and a signal.

## 0.16.0 (2026-10-16)

This release adds the response fields, event types and file uploads the SDK dropped. A field check against the API spec found them.

### New fields and values

- User profiles return `profile_picture_original` and `redirects_to_username`. Space participants, broadcasters, job accounts, article authors, Community member previews and search suggestions return `profile_picture_original`.
- The links and accounts in tombstone and interstitial notices return `screen_name` and `text`.
- `EventType` adds `follower.added`, `follower.removed`, `profile.followers.changed` and `profile.following.changed`. Account monitors, webhooks and events take and return them. Keyword monitors take the 10 post types only.
- Event data gains the `DataMonitorFollow` variant, with `followed_at`, `followed_at_exact` and `reason`. Follow event data that carries none of them reads as `DataMonitorLegacyPost` with the same fields, so branch on `event.type` to find follow events. Profile change data gains `change`, and its `previous` and `current` take counts.
- Account monitors return `insufficient_credits` as a `paused_reason`. Keyword monitors return `paused_at` and `paused_reason`.
- `account.update_locale`, `drafts.create` and `webhooks.create` return `ignored_fields`. `drafts.create` returns `DraftCreateResponse`, a `DraftDetail` subclass.
- Follower, following, verified follower and List reads return `UserListPage`, a `PaginatedUsers` subclass with `scan_limit`.
- `x.tweets.get_replies` returns `partial_before`.
- Compose results read the new multiplier note "Source default. Production value can vary." and the old one.

### File uploads

- `x.media.upload`, `x.profile.update_avatar` and `x.profile.update_banner` take `file` as well as `url`. `x.media.upload` also takes `is_long_video`. A file sends a multipart request.
- `support.tickets.create` and `support.tickets.reply` take `attachments`, 1 to 4 files.
- `content` is optional when you send `attachments`. A ticket or reply can carry files and no text.
- The README upload sample passes the required `idempotency_key`.

### Compatibility

- `XAccount` and `XAccountDetail` drop a timestamp field the API stopped returning. It always read None. Other code written for 0.15.0 keeps working, and no method, type or parameter is removed.
- `url` and `content` are optional keyword arguments now, because `file` or `attachments` can replace them. A call with neither raises `TypeError`.
- With Pydantic 1, follow events still parse as `DataMonitorLegacyPost` with their fields as extras, and `previous` and `current` of a count event read as strings. Pydantic 1 takes the first union member that fits, so `DataMonitorFollow` sits last.

## 0.15.0 (2026-10-15)

2 existing methods gain the parameter, fields and query types the API spec added.

### Changes

- `x.get_trends` takes `at`, a past time or a span such as `24h`, and reads what was trending on Twitter then. The response gains `captured_at`, when Xquik read the list from X, and `requested_at`, the time `at` asked for.
- `x.spaces.search` accepts `Live` and `Upcoming` as `query_type`. They list Spaces on air now and scheduled ones, as X's Spaces search does.

### Compatibility

- Code written for 0.14.0 keeps working. Both changes only add.

## 0.14.0 (2026-10-15)

This release adds 5 methods from the current API spec.
The SDK now covers 180 of the 186 spec operations. The other 6 search the Xquik docs or need a dashboard sign-in, so the SDK leaves them out.

### New methods

- `x.get_trends_history` reads the trends X showed for a place over a range of time. It takes `from_` for the API's `from` parameter, because `from` is a Python keyword.
- `x.get_news_story_versions` reads each version X wrote of a news story, oldest first.
- `x.community_notes` is a new resource with `retrieve_contributor`, `list_contributor_notes` and `list_contributor_deleted_notes`. They read a Community Notes contributor's note and rating counts, the notes they wrote with their posts, and the notes they deleted.

### Compatibility

- Code written for 0.13 keeps working. No existing method, type or parameter changed.

## 0.13.1 (2026-10-14)

The API and its behavior are the same as in 0.13.0.

### Documentation

- The README uses sentence case headings, active voice and whole sentences. Its facts, links and legal lines stay the same.
- The README samples have no comments. The text around each sample says what it shows.

## 0.13.0 (2026-10-13)

This release adds 50 methods from the current API spec.
It is the first release on PyPI after 0.11.2, because 0.12.0 was never uploaded there. It includes the 0.12.0 changes.

### New methods

- `events.stream` reads monitor events as server-sent events.
- `webhooks.create_telegram_link` returns a link that connects a Telegram chat.
- `x` gains `autocomplete_search`, `get_hashflags`, `get_trend_locations` and `search_places`.
- `x.analysis` gains `brand`, `classify`, `market_signals`, `news`, `sentiment` and `viral_score`, which analyze posts with AI.
- `x.broadcasts.retrieve` reads a live broadcast.
- `x.communities` gains `find`, `list_popular`, `list_suggested`, `list_topics` and `search_members`.
- `x.communities.media.list` reads media posted in a Community.
- `x.dm.delete_message` deletes 1 DM from the account's side.
- `x.jobs` gains `list_locations`, `retrieve` and `search`, which read X job listings.
- `x.lists.retrieve` reads a List, and `x.lists.retrieve_search` finds Lists.
- `x.spaces` gains `retrieve`, `retrieve_replay` and `search`, which read Spaces.
- `x.tweets` gains `check_repost`, `embed`, `get_hidden_replies`, `get_insights`, `get_retweeter_ids`, `get_subtitles`, `list_top`, `resolve_links` and `translate`.
- `x.users` gains `retrieve_affiliates`, `retrieve_articles`, `retrieve_batch_tweets`, `retrieve_follower_ids`, `retrieve_following_ids`, `retrieve_highlights`, `retrieve_insights`, `retrieve_list_memberships`, `retrieve_lists`, `retrieve_live`, `retrieve_similar`, `retrieve_subscriptions` and `translate_bio`.

### Changes

- 72 existing methods match the current spec. New optional parameters include `fields`, `omit`, `cursor` and `limit`.
- Monitors, keyword monitors and draws accept the current fields, such as `name` and `idempotency_key`.
- Doc comments use the current prices. An active monitor costs 30 credits per hour, or 720 per day.
- `x.tweets.list` returns `TweetListResponse`, a `PaginatedTweets` subclass that adds `skipped`.
- 10 response fields that held plain dictionaries are typed models now. They are `Event.data`, `EventDetail.data`, the `job` and the `results` rows of `extractions.retrieve`, and the `entities` of tweets, their long-form notes and their quoted tweets.
- Code written for 0.11.2 keeps working. Parameters and fields that the spec no longer lists stay available, and the next section covers the 2 deprecations.
- The new shared models are `Community`, `CommunityPage` and `CommunityTopic`.

### Upgrading from 0.11 & 0.12

Code written for 0.11.2 runs on 0.13 without changes.
2 older ways of calling the SDK now emit a `DeprecationWarning` and go away in a later minor version.

The first is dict access on the values that were dictionaries in 0.11 & 0.12 and are models in 0.13.

- `Event.data` and `EventDetail.data`
- `extractions.retrieve(...).job` and each row of `extractions.retrieve(...).results`
- `entities` on a tweet, on its long-form note and on its quoted tweet

On these models `value["key"]`, `value.get("key")`, `"key" in value`, `value.keys()`, `value.values()` and `value.items()` still work with the JSON key names.
They return the JSON values, so a timestamp stays a string such as `2026-09-11T20:24:45.000Z`.
Keys come in the model's field order, which can differ from the order in the response.
Iteration, `len()` and `dict(value)` need `to_dict()`.
Switch to attribute access or `to_dict()`.

```python
# 0.11 & 0.12
event.data["likeCount"]
row.get("xUsername")
tweet.entities["urls"][0]["expanded_url"]

# 0.13
event.data.like_count
row.x_username
tweet.entities.urls[0].expanded_url
row.to_dict()["xUsername"]
```

The second is the `min_faves` keyword, which `min_likes` replaces.
`min_faves` still works on the 9 tweet and user methods that took it in 0.11, and it sends the same filter as `min_likes`.
When a call passes both, `min_likes` wins.

```python
# 0.11
client.x.tweets.search(q="xquik", min_faves=25)

# 0.13
client.x.tweets.search(q="xquik", min_likes=25)
```

## 0.12.0 (2026-09-12)

- Add optional retweet timestamps with nullable `retweeted_at` response fields.
- Align extraction, profile, and tweet contracts with the current API.
- Preserve eager iterable serialization across synchronous and asynchronous requests.

## 0.11.2 (2026-08-21)

Full Changelog: [v0.11.1...v0.11.2](https://github.com/Xquik-dev/x-twitter-scraper-python/compare/v0.11.1...v0.11.2)

### Documentation

* remove repeated Python SDK copy and clarify examples

## 0.11.1 (2026-08-20)

Full Changelog: [v0.11.0...v0.11.1](https://github.com/Xquik-dev/x-twitter-scraper-python/compare/v0.11.0...v0.11.1)

### Chores

* refresh all Python dependencies ([#47](https://github.com/Xquik-dev/x-twitter-scraper-python/issues/47)) ([ab7ac3a](https://github.com/Xquik-dev/x-twitter-scraper-python/commit/ab7ac3a14ba35f379f35241d5558a111ca2de52b))


### Documentation

* refine public Python SDK text ([811c7c2](https://github.com/Xquik-dev/x-twitter-scraper-python/commit/811c7c28c26b25967283942c7a2b35ea112dee5a))

## 0.11.0 (2026-08-12)

Full Changelog: [v0.10.1...v0.11.0](https://github.com/Xquik-dev/x-twitter-scraper-python/compare/v0.10.1...v0.11.0)

### Features

* **api:** sync public contracts ([184f599](https://github.com/Xquik-dev/x-twitter-scraper-python/commit/184f599c3f27391cdeb1f3657abb79f42509c809))

## 0.10.1 (2026-08-11)

Full Changelog: [v0.10.0...v0.10.1](https://github.com/Xquik-dev/x-twitter-scraper-python/compare/v0.10.0...v0.10.1)

### Features

* **api:** api update ([1fead25](https://github.com/Xquik-dev/x-twitter-scraper-python/commit/1fead25d1da63f3f26dd08e75aba089ac487ace4))

## 0.10.0 (2026-08-11)

Full Changelog: [v0.9.0...v0.10.0](https://github.com/Xquik-dev/x-twitter-scraper-python/compare/v0.9.0...v0.10.0)

### Features

* **api:** api update ([0382bcc](https://github.com/Xquik-dev/x-twitter-scraper-python/commit/0382bcc811e1705b67dd83e49249447c5684ae76))

## 0.9.0 (2026-08-11)

Full Changelog: [v0.8.1...v0.9.0](https://github.com/Xquik-dev/x-twitter-scraper-python/compare/v0.8.1...v0.9.0)

### Features

* **api:** api update ([6001ecb](https://github.com/Xquik-dev/x-twitter-scraper-python/commit/6001ecbc6504d11d83fbebe0a3cffd83713e71bd))

## 0.8.1 (2026-08-11)

Full Changelog: [v0.8.0...v0.8.1](https://github.com/Xquik-dev/x-twitter-scraper-python/compare/v0.8.0...v0.8.1)

### Chores

* **deps:** bump github/codeql-action/upload-sarif from 4.37.1 to 4.37.6 ([#35](https://github.com/Xquik-dev/x-twitter-scraper-python/issues/35)) ([d5909c0](https://github.com/Xquik-dev/x-twitter-scraper-python/commit/d5909c0c19439d56c82de4257c3935304a0fb534))
* **deps:** bump ossf/scorecard-action from 2.4.3 to 2.4.4 ([#37](https://github.com/Xquik-dev/x-twitter-scraper-python/issues/37)) ([e985625](https://github.com/Xquik-dev/x-twitter-scraper-python/commit/e985625b02fe0aa011cbd718de6f6f0665926804))
* **deps:** bump pypa/gh-action-pypi-publish from 1.14.1 to 1.14.2 ([#42](https://github.com/Xquik-dev/x-twitter-scraper-python/issues/42)) ([0f33a5e](https://github.com/Xquik-dev/x-twitter-scraper-python/commit/0f33a5e9488c363e47942f4e35aeebd72c979f46))

## 0.8.0 (2026-07-31)

Full Changelog: [v0.7.0...v0.8.0](https://github.com/Xquik-dev/x-twitter-scraper-python/compare/v0.7.0...v0.8.0)

### Features

* **api:** add complete reply extraction, rich response contracts, and typed account outcomes ([23ab238](https://github.com/Xquik-dev/x-twitter-scraper-python/commit/23ab238d37c98eaa10ed10867d7a5e4d855f9294))

## 0.7.0 (2026-07-29)

Full Changelog: [v0.6.1...v0.7.0](https://github.com/Xquik-dev/x-twitter-scraper-python/compare/v0.6.1...v0.7.0)

### Features

* **api:** api update ([b63b37b](https://github.com/Xquik-dev/x-twitter-scraper-python/commit/b63b37b882b4d227a542f0404604927912b60e99))
* **api:** api update ([533e09c](https://github.com/Xquik-dev/x-twitter-scraper-python/commit/533e09c3b13682cc872ad9bac273dbc9f3de00ac))

## 0.6.1 (2026-07-28)

Full Changelog: [v0.6.0...v0.6.1](https://github.com/Xquik-dev/x-twitter-scraper-python/compare/v0.6.0...v0.6.1)

### Chores

* **deps:** bump google/clusterfuzzlite/actions/build_fuzzers ([#26](https://github.com/Xquik-dev/x-twitter-scraper-python/issues/26)) ([579f53a](https://github.com/Xquik-dev/x-twitter-scraper-python/commit/579f53a63f327d7f38167ebfc1e1771e7ed77f2f))
* **deps:** bump google/clusterfuzzlite/actions/run_fuzzers ([#25](https://github.com/Xquik-dev/x-twitter-scraper-python/issues/25)) ([846c5ff](https://github.com/Xquik-dev/x-twitter-scraper-python/commit/846c5ffd557a950265176758310b1a57d1e77871))
* **deps:** bump pypa/gh-action-pypi-publish from 1.14.0 to 1.14.1 ([#27](https://github.com/Xquik-dev/x-twitter-scraper-python/issues/27)) ([f8d425d](https://github.com/Xquik-dev/x-twitter-scraper-python/commit/f8d425d49a4813c7e1a427a302fc1f22a479300d))

## 0.6.0 (2026-07-24)

Full Changelog: [v0.5.2...v0.6.0](https://github.com/Xquik-dev/x-twitter-scraper-python/compare/v0.5.2...v0.6.0)

### Features

* add OpenSSF Gold quality gates ([ea3f5ef](https://github.com/Xquik-dev/x-twitter-scraper-python/commit/ea3f5efbb4ca806f9910aa5eaf37298d258b9636))


### Bug Fixes

* audit locked Python dependencies ([b3427e6](https://github.com/Xquik-dev/x-twitter-scraper-python/commit/b3427e6ea683a2cc983ad6ef4fc3c69ed3922063))


### Chores

* add per-file license evidence ([9c46658](https://github.com/Xquik-dev/x-twitter-scraper-python/commit/9c466581fd61a8314fadfb5330bad5fe53ad4b90))


### Documentation

* clarify repository discovery ([32c6e61](https://github.com/Xquik-dev/x-twitter-scraper-python/commit/32c6e61978018053b8077111c37c23bc711ceac1))

## 0.5.2 (2026-07-23)

Full Changelog: [v0.5.1...v0.5.2](https://github.com/Xquik-dev/x-twitter-scraper-python/compare/v0.5.1...v0.5.2)

### Documentation

* map common X data tasks ([9c5827e](https://github.com/Xquik-dev/x-twitter-scraper-python/commit/9c5827e8a0ec1fbdffe66938bfaddff357fe7f01))

## 0.5.1 (2026-07-22)

Full Changelog: [v0.5.0...v0.5.1](https://github.com/Xquik-dev/x-twitter-scraper-python/compare/v0.5.0...v0.5.1)

### Chores

* sync generated SDK contracts ([5873bd3](https://github.com/Xquik-dev/x-twitter-scraper-python/commit/5873bd3a62b3f1fa9ff76e9f729527e8a9f0f57f))

## 0.5.0 (2026-07-22)

Full Changelog: [v0.4.3...v0.5.0](https://github.com/Xquik-dev/x-twitter-scraper-python/compare/v0.4.3...v0.5.0)

### Features

* **api:** propagate durable write actions ([71d3e5f](https://github.com/Xquik-dev/x-twitter-scraper-python/commit/71d3e5f072f8f3d15bf65e1b2f2ab2d5404479dd))
* **api:** propagate production write-action contract ([8d10d43](https://github.com/Xquik-dev/x-twitter-scraper-python/commit/8d10d435084eae9d61d8ddc72efe9a76f5cdc133))

## 0.4.2 (2026-07-14)

Full Changelog: [v0.4.1...v0.4.2](https://github.com/Xquik-dev/x-twitter-scraper-python/compare/v0.4.1...v0.4.2)

### Security

* replace long-lived PyPI credentials with trusted publishing
* isolate builds from OIDC publishing and protect release tags
* update audited dependencies and require supported Python 3.10 or higher

## 0.4.1 (2026-04-25)

Full Changelog: [v0.4.0...v0.4.1](https://github.com/Xquik-dev/x-twitter-scraper-python/compare/v0.4.0...v0.4.1)

### Chores

* **internal:** more robust bootstrap script ([69aa90c](https://github.com/Xquik-dev/x-twitter-scraper-python/commit/69aa90c4cb22f105848e073fc4130e5c79db12aa))


### Documentation

* add Contributor Covenant 2.1 Code of Conduct ([06635a2](https://github.com/Xquik-dev/x-twitter-scraper-python/commit/06635a2a9951934ecca52515211dbcec2714e46f))

## 0.4.0 (2026-04-22)

Full Changelog: [v0.3.1...v0.4.0](https://github.com/Xquik-dev/x-twitter-scraper-python/compare/v0.3.1...v0.4.0)

### Features

* **api:** api update ([ea97c97](https://github.com/Xquik-dev/x-twitter-scraper-python/commit/ea97c97b83f9388dfe339655bd7e1e2f39bf8537))
* **api:** api update ([9ab5907](https://github.com/Xquik-dev/x-twitter-scraper-python/commit/9ab59079a7538deaedc38cb221ba6421ff4dd39a))
* **api:** api update ([e6edd37](https://github.com/Xquik-dev/x-twitter-scraper-python/commit/e6edd371ab5a80748ae26a0173206e89634c5da5))
* **api:** api update ([8e576ed](https://github.com/Xquik-dev/x-twitter-scraper-python/commit/8e576ed647806a054a3f6b7f3be7dbcaffb36aef))


### Bug Fixes

* ensure file data are only sent as 1 parameter ([c86dcf1](https://github.com/Xquik-dev/x-twitter-scraper-python/commit/c86dcf186aed37ef154028b708bc9cdf3a56bf39))
* escape ampersand in OpenAPI summaries for C# XML docs ([d2d9141](https://github.com/Xquik-dev/x-twitter-scraper-python/commit/d2d9141e286e7f032f9aec934e93f33414c7221e))


### Performance Improvements

* **client:** optimize file structure copying in multipart requests ([eb0688d](https://github.com/Xquik-dev/x-twitter-scraper-python/commit/eb0688d0ae9da72c17a1b3550e0221d2f81a9ef4))


### Chores

* sync OpenAPI spec ([e7bfdb7](https://github.com/Xquik-dev/x-twitter-scraper-python/commit/e7bfdb76972a4d2c6b5ddb5f0f1f815579fd175d))
* wire production_repo for all targets ([18d4cc3](https://github.com/Xquik-dev/x-twitter-scraper-python/commit/18d4cc3d3c5796aaa637f3841224dfaa9e076a5b))

## 0.3.1 (2026-04-08)

Full Changelog: [v0.3.0...v0.3.1](https://github.com/Xquik-dev/x-twitter-scraper-python/compare/v0.3.0...v0.3.1)

### Chores

* update SDK settings ([e2ff786](https://github.com/Xquik-dev/x-twitter-scraper-python/commit/e2ff78681cdf29128336f66240aa1ca30ec605d3))

## 0.3.0 (2026-04-08)

Full Changelog: [v0.2.0...v0.3.0](https://github.com/Xquik-dev/x-twitter-scraper-python/compare/v0.2.0...v0.3.0)

### Features

* **api:** api update ([95f41f1](https://github.com/Xquik-dev/x-twitter-scraper-python/commit/95f41f169819933331d1f5099dd49bec9f54c153))
* **api:** api update ([1099626](https://github.com/Xquik-dev/x-twitter-scraper-python/commit/10996263a67c92aed9a32c6b08d665a314481efd))
* **api:** api update ([4da9b26](https://github.com/Xquik-dev/x-twitter-scraper-python/commit/4da9b26da35aaf2d98decc7589df0a441decc54e))
* **api:** api update ([a4aab27](https://github.com/Xquik-dev/x-twitter-scraper-python/commit/a4aab2774ebcd526a8d8e1bb141f245fa39a44da))
* **api:** api update ([6595833](https://github.com/Xquik-dev/x-twitter-scraper-python/commit/65958335df38ea35208109db2248093a51f6563b))
* **api:** api update ([9059aff](https://github.com/Xquik-dev/x-twitter-scraper-python/commit/9059aff529800e915fda0f8c3f1c0e19234f3057))
* **api:** api update ([e52e7fb](https://github.com/Xquik-dev/x-twitter-scraper-python/commit/e52e7fba2cb13cdc2dd75fcfe4d281e7e28d445c))


### Bug Fixes

* **client:** preserve hardcoded query params when merging with user params ([6ce9027](https://github.com/Xquik-dev/x-twitter-scraper-python/commit/6ce902711cfc8cfac19f9adbddcc37762d0a6517))


### Chores

* update SDK settings ([60a1489](https://github.com/Xquik-dev/x-twitter-scraper-python/commit/60a1489a526d1b98b2a11e39b835bd7ce552feb1))

## 0.2.0 (2026-04-01)

Full Changelog: [v0.1.3...v0.2.0](https://github.com/Xquik-dev/x-twitter-scraper-python/compare/v0.1.3...v0.2.0)

### Features

* **api:** api update ([dcfbf4f](https://github.com/Xquik-dev/x-twitter-scraper-python/commit/dcfbf4f110165019fa851654c1911715009be8bb))
* **api:** api update ([017a1e4](https://github.com/Xquik-dev/x-twitter-scraper-python/commit/017a1e4dd340690e38449cb036f40d3f6b1360b9))


### Chores

* update SDK settings ([3f45efe](https://github.com/Xquik-dev/x-twitter-scraper-python/commit/3f45efe97044b419663bd45d9f769bf2af860c0b))

## 0.1.3 (2026-03-30)

Full Changelog: [v0.1.2...v0.1.3](https://github.com/Xquik-dev/x-twitter-scraper-python/compare/v0.1.2...v0.1.3)

### Chores

* update SDK settings ([a9763c8](https://github.com/Xquik-dev/x-twitter-scraper-python/commit/a9763c8307b60d60168f39f087ab7c6451da3205))
* update SDK settings ([bf5ef3f](https://github.com/Xquik-dev/x-twitter-scraper-python/commit/bf5ef3f999e34f9f0091e9314b053bc0081b9fa3))

## 0.1.2 (2026-03-30)

Full Changelog: [v0.1.1...v0.1.2](https://github.com/Xquik-dev/x-twitter-scraper-python/compare/v0.1.1...v0.1.2)

### Chores

* resolve merge conflict, accept codegen changes ([ee87c63](https://github.com/Xquik-dev/x-twitter-scraper-python/commit/ee87c630b5ab9e343dbf5f76a1ed3654339e7080))
* update SDK settings ([8ff770f](https://github.com/Xquik-dev/x-twitter-scraper-python/commit/8ff770f05d0a8d2c21785d5c0a39d6c1cb70fd40))
* update SDK settings ([80207f7](https://github.com/Xquik-dev/x-twitter-scraper-python/commit/80207f74d3d1e3dd8900bf4ad029231f603d1b3a))

## 0.1.1 (2026-03-30)

### Chores

* update SDK settings ([3ff9848](https://github.com/Xquik-dev/x-twitter-scraper-python/commit/3ff98489454de0a9bcd2378c214e5407a7c04f53))

## 0.1.0 (2026-03-30)

### Features

* **api:** api update ([3e4e51b](https://github.com/Xquik-dev/x-twitter-scraper-python/commit/3e4e51bfa74558e9d38d3b1aba5ff55785f638d3))
* **api:** api update ([f345fe8](https://github.com/Xquik-dev/x-twitter-scraper-python/commit/f345fe83851e7bc2432ffb56c1e566e545a79161))
* **api:** api update ([9030f48](https://github.com/Xquik-dev/x-twitter-scraper-python/commit/9030f48f5e1d4871688fe853ab5816e2c8bf568c))


### Chores

* update SDK settings ([a785253](https://github.com/Xquik-dev/x-twitter-scraper-python/commit/a785253547f3d806ece2f24a3f9c5221f1002d07))
* update SDK settings ([8211ff8](https://github.com/Xquik-dev/x-twitter-scraper-python/commit/8211ff844687e6cde33ffaeff033beccbd5004b6))
* update SDK settings ([eb39475](https://github.com/Xquik-dev/x-twitter-scraper-python/commit/eb39475765007dc0a20767d4811f542b3cda4b38))
