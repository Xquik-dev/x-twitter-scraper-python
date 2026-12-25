# SPDX-FileCopyrightText: 2026 Xquik contributors
#
# SPDX-License-Identifier: Apache-2.0

from __future__ import annotations

from typing import Any, Union, Iterable, cast
from datetime import date, datetime
from typing_extensions import Literal

import httpx

from ..types import (
    extraction_run_params,
    extraction_list_params,
    extraction_retrieve_params,
    extraction_estimate_cost_params,
    extraction_export_results_params,
)
from .._types import Body, Omit, Query, Headers, NotGiven, SequenceNotStr, omit, not_given
from .._utils import path_template, maybe_transform, strip_not_given, async_maybe_transform
from .._compat import cached_property
from .._resource import SyncAPIResource, AsyncAPIResource
from .._response import (
    BinaryAPIResponse,
    AsyncBinaryAPIResponse,
    StreamedBinaryAPIResponse,
    AsyncStreamedBinaryAPIResponse,
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    to_custom_raw_response_wrapper,
    async_to_streamed_response_wrapper,
    to_custom_streamed_response_wrapper,
    async_to_custom_raw_response_wrapper,
    async_to_custom_streamed_response_wrapper,
)
from .._base_client import make_request_options
from ..types.extraction_run_response import ExtractionRunResponse
from ..types.extraction_list_response import ExtractionListResponse
from ..types.extraction_cancel_response import ExtractionCancelResponse
from ..types.extraction_retrieve_response import ExtractionRetrieveResponse
from ..types.extraction_estimate_cost_response import ExtractionEstimateCostResponse

__all__ = ["ExtractionsResource", "AsyncExtractionsResource"]


class ExtractionsResource(SyncAPIResource):
    """Saved or bulk data extraction (23 tool types)"""

    @cached_property
    def with_raw_response(self) -> ExtractionsResourceWithRawResponse:
        """
        Prefix for any HTTP method call that returns the raw response object instead of the parsed content.

        For more information, see https://www.github.com/Xquik-dev/x-twitter-scraper-python#accessing-raw-response-data
        """
        return ExtractionsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> ExtractionsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/Xquik-dev/x-twitter-scraper-python#with_streaming_response
        """
        return ExtractionsResourceWithStreamingResponse(self)

    def retrieve(
        self,
        id: str,
        *,
        cursor: str | Omit = omit,
        field_style: Literal["source", "camelCase", "snake_case"] | Omit = omit,
        include_raw: bool | Omit = omit,
        limit: int | Omit = omit,
        output_mode: Literal["compact", "full", "raw"] | Omit = omit,
        output_preset: Literal["nested", "flat"] | Omit = omit,
        wait: int | Omit = omit,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ExtractionRetrieveResponse:
        """Returns status and up to 10,000 results.

        Follow nextCursor when hasMore is true.

        Args:
          cursor: Previous nextCursor. The after alias also works. Offset pagination is not
              supported.

          field_style: Preserve source keys or convert result field names.

          include_raw: Use outputMode=raw instead.

          limit: Maximum results per page (1-10000, default 100).

          output_mode: Use compact for core fields and tweet counts, full for nested enrichment, or raw
              for a source copy.

          output_preset: Keep enrichment nested or merge it into each result.

          wait: Wait up to this many seconds when the job is active.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return self._get(
            path_template("/extractions/{id}", id=id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "cursor": cursor,
                        "field_style": field_style,
                        "include_raw": include_raw,
                        "limit": limit,
                        "output_mode": output_mode,
                        "output_preset": output_preset,
                        "wait": wait,
                    },
                    extraction_retrieve_params.ExtractionRetrieveParams,
                ),
            ),
            cast_to=ExtractionRetrieveResponse,
        )

    def list(
        self,
        *,
        cursor: str | Omit = omit,
        limit: int | Omit = omit,
        status: Literal["pending", "running", "canceled", "completed", "failed"] | Omit = omit,
        tool_type: Literal[
            "article_extractor",
            "community_extractor",
            "community_moderator_explorer",
            "community_post_extractor",
            "community_search",
            "favoriters",
            "follower_explorer",
            "following_explorer",
            "list_follower_explorer",
            "list_member_extractor",
            "list_post_extractor",
            "mention_extractor",
            "people_search",
            "post_extractor",
            "quote_extractor",
            "reply_extractor",
            "repost_extractor",
            "space_explorer",
            "thread_extractor",
            "tweet_search_extractor",
            "user_affiliates",
            "user_likes",
            "user_media",
            "verified_follower_explorer",
        ]
        | Omit = omit,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ExtractionListResponse:
        """
        Returns extraction jobs with status and result counts.

        Args:
          cursor: Previous nextCursor. The after alias also works. Offset pagination is not
              supported.

          limit: Maximum items per page: 1 to 100, default 50. Credits can reduce paid results.
              With none affordable, it returns 402 insufficient_credits.

          status: Filter by job status

          tool_type: Filter by extraction tool type

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get(
            "/extractions",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "cursor": cursor,
                        "limit": limit,
                        "status": status,
                        "tool_type": tool_type,
                    },
                    extraction_list_params.ExtractionListParams,
                ),
            ),
            cast_to=ExtractionListResponse,
        )

    def cancel(
        self,
        id: str,
        *,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ExtractionCancelResponse:
        """
        Cancels an active extraction without charging or saving rows.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return self._delete(
            path_template("/extractions/{id}", id=id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=ExtractionCancelResponse,
        )

    def estimate_cost(
        self,
        *,
        tool_type: Literal[
            "article_extractor",
            "community_extractor",
            "community_moderator_explorer",
            "community_post_extractor",
            "community_search",
            "favoriters",
            "follower_explorer",
            "following_explorer",
            "list_follower_explorer",
            "list_member_extractor",
            "list_post_extractor",
            "mention_extractor",
            "people_search",
            "post_extractor",
            "quote_extractor",
            "reply_extractor",
            "repost_extractor",
            "space_explorer",
            "thread_extractor",
            "tweet_search_extractor",
            "user_affiliates",
            "user_likes",
            "user_media",
            "verified_follower_explorer",
        ],
        advanced_query: str | Omit = omit,
        any_words: str | Omit = omit,
        bio_contains: str | Omit = omit,
        blue_verified_only: bool | Omit = omit,
        bounding_box: str | Omit = omit,
        business_email_only: bool | Omit = omit,
        card_name: str | Omit = omit,
        cashtags: str | Omit = omit,
        collection_strategy: Literal["auto", "complete", "direct", "search", "thread"] | Omit = omit,
        conversation_id: str | Omit = omit,
        dedupe_across_targets: bool | Omit = omit,
        dedupe_mode: Literal["none", "first", "merge"] | Omit = omit,
        email_domains: str | Omit = omit,
        enrich_profiles: bool | Omit = omit,
        exact_phrase: str | Omit = omit,
        exclude_original_author: bool | Omit = omit,
        exclude_source: str | Omit = omit,
        exclude_words: str | Omit = omit,
        from_user: str | Omit = omit,
        geocode: str | Omit = omit,
        has_email: bool | Omit = omit,
        hashtags: str | Omit = omit,
        has_location: bool | Omit = omit,
        has_media_only: bool | Omit = omit,
        has_website: bool | Omit = omit,
        image_shows: str | Omit = omit,
        include_original_post: bool | Omit = omit,
        include_search_terms: bool | Omit = omit,
        include_target_metadata: bool | Omit = omit,
        in_reply_to_tweet_id: str | Omit = omit,
        language: str | Omit = omit,
        list_id: str | Omit = omit,
        location_contains: str | Omit = omit,
        max_depth: int | Omit = omit,
        max_followers: int | Omit = omit,
        max_following: int | Omit = omit,
        max_id: str | Omit = omit,
        max_items_per_target: int | Omit = omit,
        max_likes: int | Omit = omit,
        max_pages_per_target: int | Omit = omit,
        max_posts: int | Omit = omit,
        max_quotes: int | Omit = omit,
        max_replies: int | Omit = omit,
        max_retweets: int | Omit = omit,
        media_type: Literal["images", "videos", "gifs", "media", "links", "none"] | Omit = omit,
        mentioning: str | Omit = omit,
        min_account_age_days: int | Omit = omit,
        min_bookmarks: int | Omit = omit,
        min_faves: int | Omit = omit,
        min_followers: int | Omit = omit,
        min_following: int | Omit = omit,
        min_posts: int | Omit = omit,
        min_quotes: int | Omit = omit,
        min_replies: int | Omit = omit,
        min_retweets: int | Omit = omit,
        min_views: int | Omit = omit,
        native_retweets: bool | Omit = omit,
        near: str | Omit = omit,
        news: bool | Omit = omit,
        overlap_mode: bool | Omit = omit,
        place: str | Omit = omit,
        place_country: str | Omit = omit,
        point_radius: str | Omit = omit,
        query_type: Literal["Latest", "Top", "Both", "relevance"] | Omit = omit,
        quotes: Literal["include", "exclude", "only"] | Omit = omit,
        quotes_of_tweet_id: str | Omit = omit,
        relation_targets: Iterable[extraction_estimate_cost_params.RelationTarget] | Omit = omit,
        replies: Literal["include", "exclude", "only"] | Omit = omit,
        results_limit: int | Omit = omit,
        retweets: Literal["include", "exclude", "only"] | Omit = omit,
        retweets_of_tweet_id: str | Omit = omit,
        safe: bool | Omit = omit,
        scope: Literal["all", "direct", "nested"] | Omit = omit,
        search_queries: SequenceNotStr[str] | Omit = omit,
        search_query: str | Omit = omit,
        since_date: Union[str, date] | Omit = omit,
        since_id: str | Omit = omit,
        since_time: Union[Union[str, datetime], int] | Omit = omit,
        sort: Literal["relevance", "latest", "oldest", "likes"] | Omit = omit,
        source: str | Omit = omit,
        start_cursor: str | Omit = omit,
        target_community_id: str | Omit = omit,
        target_community_ids: SequenceNotStr[str] | Omit = omit,
        target_list_id: str | Omit = omit,
        target_list_ids: SequenceNotStr[str] | Omit = omit,
        targets: SequenceNotStr[extraction_estimate_cost_params.Target] | Omit = omit,
        target_space_id: str | Omit = omit,
        target_tweet_id: str | Omit = omit,
        target_tweet_ids: SequenceNotStr[str] | Omit = omit,
        target_username: str | Omit = omit,
        target_usernames: SequenceNotStr[str] | Omit = omit,
        text_only_terms: str | Omit = omit,
        topic: str | Omit = omit,
        to_user: str | Omit = omit,
        until_date: Union[str, date] | Omit = omit,
        until_time: Union[Union[str, datetime], int] | Omit = omit,
        url: str | Omit = omit,
        username_contains: str | Omit = omit,
        verified_only: bool | Omit = omit,
        verified_type: str | Omit = omit,
        within: str | Omit = omit,
        within_time: str | Omit = omit,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ExtractionEstimateCostResponse:
        """
        Estimates extraction cost without creating a job.

        Args:
          tool_type: Identifier for the extraction tool used to run a job.

          advanced_query: Raw advanced search query appended as-is (tweet_search_extractor)

          any_words: Any matching term or phrase (tweet_search_extractor).

          bio_contains: Match any bio term, ignoring case. Separate terms with commas or lines.

          blue_verified_only: Return only Blue-verified Tweet authors. On a tool that returns users, return
              only profiles X marks as blue verified.

          bounding_box: Geo bounding box, e.g. -74.1 40.6 -73.9 40.8 (tweet_search_extractor)

          business_email_only: Require an email the profile publishes outside free webmail, such as Gmail.

          card_name: Require Tweet cards whose name matches this value.

          cashtags: Matching cashtags (tweet_search_extractor).

          collection_strategy: Reply collection strategy.

          conversation_id: Conversation ID filter (tweet_search_extractor)

          dedupe_across_targets: Merge duplicate results across collection targets.

          dedupe_mode: Keep target duplicates, first rows, or merged overlap.

          email_domains: Require an email at one of these domains. Separate domains with commas.
              Subdomains match.

          enrich_profiles: Add each user's full profile to follower_explorer, following_explorer,
              verified_follower_explorer, people_search & repost_extractor rows. Jobs take
              longer.

          exact_phrase: Exact phrase to match (tweet_search_extractor)

          exclude_original_author: Exclude replies from the source author.

          exclude_source: X search ignores excludeSource, so an extraction with it returns unfiltered
              rows. Its answers carry `Deprecation` & `Sunset` headers. From 2027-01-15 an
              extraction with it answers 424 `search_unavailable` & charges nothing.

          exclude_words: Excluded terms or phrases (tweet_search_extractor).

          from_user: Filter by author username (tweet_search_extractor)

          geocode: X search no longer supports geocode. An extraction with it answers 424
              `search_unavailable` & charges nothing.

          has_email: Require an email the profile publishes.

          hashtags: Matching hashtags (tweet_search_extractor).

          has_location: Require a profile location.

          has_media_only: Return only replies with media.

          has_website: Require a profile website.

          image_shows: Keep only the posts whose photos show this. Use charts, screenshots,
              product_photos, memes or people, or describe it in your own words. Each post with a
              safe photo is checked, & each stored post costs 2 credits instead of its read price.
              Posts without a safe photo aren't checked, billed or stored, & a post the filter drops
              costs nothing. resultsLimit caps the posts read. Works with tools that return posts.
              Send topic or imageShows, not both.

          include_original_post: Include the source post in reply results.

          include_search_terms: Add matching search terms to collection metadata.

          include_target_metadata: Add source target metadata to each result.

          in_reply_to_tweet_id: Only replies to this tweet ID (tweet_search_extractor)

          language: Tweet or Community search language.

          list_id: Search within a list ID (tweet_search_extractor)

          location_contains: Required profile location text.

          max_depth: Maximum nested reply depth.

          max_followers: Maximum follower count for profile results.

          max_following: Maximum following count for profile results.

          max_id: Require Tweet IDs at or below this ID.

          max_items_per_target: Maximum results collected for each target.

          max_likes: Maximum Tweet like count.

          max_pages_per_target: Reply pages collected for each target.

          max_posts: Maximum post count for profile results.

          max_quotes: Maximum Tweet quote count.

          max_replies: Maximum Tweet reply count.

          max_retweets: Maximum Tweet repost count.

          media_type: Tweet or Community search media.

          mentioning: Mentions this username (tweet_search_extractor).

          min_account_age_days: Minimum profile age in days.

          min_bookmarks: Minimum Tweet bookmark count.

          min_faves: Tweet or Community search minimum likes.

          min_followers: Minimum follower count for profile results.

          min_following: Minimum following count for profile results.

          min_posts: Minimum post count for profile results.

          min_quotes: Minimum quote count threshold (tweet_search_extractor)

          min_replies: Tweet or Community search minimum replies.

          min_retweets: Tweet or Community search minimum reposts.

          min_views: Tweet or Community search minimum views.

          native_retweets: Tweet or Community search native reposts.

          near: Restrict Tweet search to this place name.

          news: X search no longer supports filter:news. An extraction with news true answers
              424 `search_unavailable` & charges nothing.

          overlap_mode: Shortcut for dedupeMode=merge.

          place: Search within a place ID (tweet_search_extractor)

          place_country: Search within a country code (tweet_search_extractor)

          point_radius: Geo point radius, e.g. -73.99 40.73 25mi (tweet_search_extractor)

          query_type: Use Top for engagement. The relevance alias maps to Top.

          quotes: Choose whether tweet search includes, excludes, or isolates quotes.

          quotes_of_tweet_id: Only quotes of this tweet ID (tweet_search_extractor)

          relation_targets: Profile relations processed within one job. Protected profiles are skipped & the
              job ends with partial_failure.

          replies: Choose whether tweet search includes, excludes, or isolates replies.

          results_limit: Maximum unique results to emit. Billing follows emitted results, not this upper
              bound.

          retweets: Choose whether tweet search includes, excludes, or isolates reposts.

          retweets_of_tweet_id: Only retweets of this tweet ID (tweet_search_extractor)

          safe: Apply safe-search filtering to Tweet results.

          scope: Reply depth scope.

          search_queries: Search queries processed as one collection job. Each follows the rules of
              searchQuery, its structured fields & 512-character limit included.

          search_query: Required for tweet_search_extractor, people_search & community_search.
              tweet_search_extractor adds the structured search fields, such as fromUser &
              minFaves, to this query. X searches up to 512 characters. A longer tweet or
              people search answers 400, counted with the added fields.

          since_date: Tweet or Community search start date.

          since_id: Require Tweet IDs above this ID.

          since_time: Reply start time as ISO 8601 or Unix seconds.

          sort: Reply result order.

          source: X search no longer supports source. An extraction with it answers 424
              `search_unavailable` & charges nothing.

          start_cursor: Resume one reply target from this cursor.

          target_community_id: Required for community_post_extractor & community_search.

          target_community_ids: Community IDs processed as one collection job.

          target_list_id: Required for list_follower_explorer, list_member_extractor &
              list_post_extractor.

          target_list_ids: List IDs processed as one collection job.

          targets: Mixed targets auto-routed within one job. Use tweet, replies, quotes, thread, or
              profile_media kinds to collect attached media. Protected profiles are skipped &
              the job ends with partial_failure.

          target_space_id: Required for space_explorer. X names a Space's hosts & speakers without counts
              or bio, so Xquik reads each one's profile. Rows carry it, & profile filters such
              as minFollowers check it.

          target_tweet_ids: Tweet IDs processed as one collection job.

          target_usernames: Usernames processed concurrently in one job. With tweet_search_extractor, each
              username collects posts. Post & media jobs skip a protected profile & end with
              partial_failure.

          text_only_terms: Collects a post only when 1 of these words or quoted phrases is in its
              text, a link, its card or a quoted post. The author's name and username don't count.

          topic: Keep only the posts about this topic, such as "the Rust programming language". Each
              post the job reads is checked, only matching posts are stored, & each stored post
              costs 2 credits instead of its read price. A post the filter drops costs nothing.
              resultsLimit caps the posts read & checked. Works with tools that return posts. Send
              topic or imageShows, not both.

          to_user: Replies to this username (tweet_search_extractor).

          until_date: Tweet or Community search end date.

          until_time: Reply end time as ISO 8601 or Unix seconds.

          url: URL substring or domain filter (tweet_search_extractor)

          username_contains: Required username text.

          verified_only: Tweet or Community search verified authors.

          verified_type: Exact profile verification type.

          within: X search no longer supports within. An extraction with it answers 424
              `search_unavailable` & charges nothing. Use near alone.

          within_time: Restrict Tweets to this recent time window.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._post(
            "/extractions/estimate",
            body=maybe_transform(
                {
                    "tool_type": tool_type,
                    "advanced_query": advanced_query,
                    "any_words": any_words,
                    "bio_contains": bio_contains,
                    "blue_verified_only": blue_verified_only,
                    "bounding_box": bounding_box,
                    "business_email_only": business_email_only,
                    "card_name": card_name,
                    "cashtags": cashtags,
                    "collection_strategy": collection_strategy,
                    "conversation_id": conversation_id,
                    "dedupe_across_targets": dedupe_across_targets,
                    "dedupe_mode": dedupe_mode,
                    "email_domains": email_domains,
                    "enrich_profiles": enrich_profiles,
                    "exact_phrase": exact_phrase,
                    "exclude_original_author": exclude_original_author,
                    "exclude_source": exclude_source,
                    "exclude_words": exclude_words,
                    "from_user": from_user,
                    "geocode": geocode,
                    "has_email": has_email,
                    "hashtags": hashtags,
                    "has_location": has_location,
                    "has_media_only": has_media_only,
                    "has_website": has_website,
                    "image_shows": image_shows,
                    "include_original_post": include_original_post,
                    "include_search_terms": include_search_terms,
                    "include_target_metadata": include_target_metadata,
                    "in_reply_to_tweet_id": in_reply_to_tweet_id,
                    "language": language,
                    "list_id": list_id,
                    "location_contains": location_contains,
                    "max_depth": max_depth,
                    "max_followers": max_followers,
                    "max_following": max_following,
                    "max_id": max_id,
                    "max_items_per_target": max_items_per_target,
                    "max_likes": max_likes,
                    "max_pages_per_target": max_pages_per_target,
                    "max_posts": max_posts,
                    "max_quotes": max_quotes,
                    "max_replies": max_replies,
                    "max_retweets": max_retweets,
                    "media_type": media_type,
                    "mentioning": mentioning,
                    "min_account_age_days": min_account_age_days,
                    "min_bookmarks": min_bookmarks,
                    "min_faves": min_faves,
                    "min_followers": min_followers,
                    "min_following": min_following,
                    "min_posts": min_posts,
                    "min_quotes": min_quotes,
                    "min_replies": min_replies,
                    "min_retweets": min_retweets,
                    "min_views": min_views,
                    "native_retweets": native_retweets,
                    "near": near,
                    "news": news,
                    "overlap_mode": overlap_mode,
                    "place": place,
                    "place_country": place_country,
                    "point_radius": point_radius,
                    "query_type": query_type,
                    "quotes": quotes,
                    "quotes_of_tweet_id": quotes_of_tweet_id,
                    "relation_targets": relation_targets,
                    "replies": replies,
                    "results_limit": results_limit,
                    "retweets": retweets,
                    "retweets_of_tweet_id": retweets_of_tweet_id,
                    "safe": safe,
                    "scope": scope,
                    "search_queries": search_queries,
                    "search_query": search_query,
                    "since_date": since_date,
                    "since_id": since_id,
                    "since_time": since_time,
                    "sort": sort,
                    "source": source,
                    "start_cursor": start_cursor,
                    "target_community_id": target_community_id,
                    "target_community_ids": target_community_ids,
                    "target_list_id": target_list_id,
                    "target_list_ids": target_list_ids,
                    "targets": targets,
                    "target_space_id": target_space_id,
                    "target_tweet_id": target_tweet_id,
                    "target_tweet_ids": target_tweet_ids,
                    "target_username": target_username,
                    "target_usernames": target_usernames,
                    "text_only_terms": text_only_terms,
                    "topic": topic,
                    "to_user": to_user,
                    "until_date": until_date,
                    "until_time": until_time,
                    "url": url,
                    "username_contains": username_contains,
                    "verified_only": verified_only,
                    "verified_type": verified_type,
                    "within": within,
                    "within_time": within_time,
                },
                extraction_estimate_cost_params.ExtractionEstimateCostParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=ExtractionEstimateCostResponse,
        )

    def export_results(
        self,
        id: str,
        *,
        format: Literal["csv", "html", "json", "md", "md-document", "pdf", "txt", "xlsx"],
        business_email_only: bool | Omit = omit,
        change: Literal["added", "removed"] | Omit = omit,
        compare: str | Omit = omit,
        email_domains: str | Omit = omit,
        has_description: bool | Omit = omit,
        has_email: bool | Omit = omit,
        has_location: bool | Omit = omit,
        has_media: bool | Omit = omit,
        has_website: bool | Omit = omit,
        hide_fake: bool | Omit = omit,
        hide_inactive: bool | Omit = omit,
        joined_since: Union[str, date] | Omit = omit,
        joined_until: Union[str, date] | Omit = omit,
        lang: str | Omit = omit,
        location: str | Omit = omit,
        max_followers: int | Omit = omit,
        max_following: int | Omit = omit,
        max_posts: int | Omit = omit,
        min_followers: int | Omit = omit,
        min_following: int | Omit = omit,
        min_likes: int | Omit = omit,
        min_posts: int | Omit = omit,
        min_replies: int | Omit = omit,
        min_retweets: int | Omit = omit,
        min_views: int | Omit = omit,
        search: str | Omit = omit,
        since_date: Union[str, date] | Omit = omit,
        until_date: Union[str, date] | Omit = omit,
        verified: bool | Omit = omit,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> BinaryAPIResponse:
        """Downloads completed extraction results in the requested format.

        JSON rows also
        keep each result's nested `enrichmentData`, as `GET /extractions/{id}` returns
        it.

        Args:
          format: Export file format

          business_email_only: Require an email outside free webmail, such as Gmail, in the row's Email column.

          change: With compare, `added` keeps this run's new rows and `removed` keeps the earlier
              run's rows that this run lacks. The default is `added`. A run of another account
              ignores it.

          compare: ID of another run of this tool. For an earlier whole run of the same account, the
              export holds only the rows that differ. For a run of another account, it holds only
              this run's rows that the other run also lists.

          email_domains: Require the row's email at one of these domains. Separate domains with commas.
              Subdomains match.

          has_description: Require a non-empty description.

          has_email: Require an email in the row's Email column.

          has_location: Require a non-empty location.

          has_media: Require media.

          has_website: Require a website on the profile.

          hide_fake: Drop accounts with at least 3 of these signs. No posts, a default picture, an
              empty bio, or following at least 100 accounts and 10 times their followers.

          hide_inactive: Drop accounts with under 1 post a month since joining that are at least 180
              days old.

          joined_since: Keep accounts that joined X on this UTC day or later.

          joined_until: Keep accounts that joined X before this UTC day.

          lang: Filter by language code.

          location: Keep accounts whose location contains this text.

          max_followers: Maximum follower count.

          max_following: Maximum following count.

          max_posts: Maximum post count.

          min_followers: Minimum follower count.

          min_following: Minimum following count.

          min_likes: Minimum like count.

          min_posts: Minimum post count.

          min_replies: Minimum reply count.

          min_retweets: Minimum repost count.

          min_views: Minimum view count.

          search: Search exported result text.

          since_date: Include results on or after this date, from 00:00 UTC. An ISO 8601 time starts
              at that instant. Results without a post date are left out. An empty value sets
              no filter.

          until_date: Include results on or before this date, inclusive, through 23:59:59 UTC. An ISO
              8601 time ends at that instant. Results without a post date are left out. An
              empty value sets no filter.

          verified: Filter by verified status.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        extra_headers = {"Accept": "application/octet-stream", **(extra_headers or dict[str, str | Omit]())}
        return self._get(
            path_template("/extractions/{id}/export", id=id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "format": format,
                        "business_email_only": business_email_only,
                        "change": change,
                        "compare": compare,
                        "email_domains": email_domains,
                        "has_description": has_description,
                        "has_email": has_email,
                        "has_location": has_location,
                        "has_media": has_media,
                        "has_website": has_website,
                        "hide_fake": hide_fake,
                        "hide_inactive": hide_inactive,
                        "joined_since": joined_since,
                        "joined_until": joined_until,
                        "lang": lang,
                        "location": location,
                        "max_followers": max_followers,
                        "max_following": max_following,
                        "max_posts": max_posts,
                        "min_followers": min_followers,
                        "min_following": min_following,
                        "min_likes": min_likes,
                        "min_posts": min_posts,
                        "min_replies": min_replies,
                        "min_retweets": min_retweets,
                        "min_views": min_views,
                        "search": search,
                        "since_date": since_date,
                        "until_date": until_date,
                        "verified": verified,
                    },
                    extraction_export_results_params.ExtractionExportResultsParams,
                ),
            ),
            cast_to=BinaryAPIResponse,
        )

    def run(
        self,
        *,
        tool_type: Literal[
            "article_extractor",
            "community_extractor",
            "community_moderator_explorer",
            "community_post_extractor",
            "community_search",
            "favoriters",
            "follower_explorer",
            "following_explorer",
            "list_follower_explorer",
            "list_member_extractor",
            "list_post_extractor",
            "mention_extractor",
            "people_search",
            "post_extractor",
            "quote_extractor",
            "reply_extractor",
            "repost_extractor",
            "space_explorer",
            "thread_extractor",
            "tweet_search_extractor",
            "user_affiliates",
            "user_likes",
            "user_media",
            "verified_follower_explorer",
        ],
        dry_run: bool | Omit = omit,
        advanced_query: str | Omit = omit,
        any_words: str | Omit = omit,
        bio_contains: str | Omit = omit,
        blue_verified_only: bool | Omit = omit,
        bounding_box: str | Omit = omit,
        business_email_only: bool | Omit = omit,
        card_name: str | Omit = omit,
        cashtags: str | Omit = omit,
        collection_strategy: Literal["auto", "complete", "direct", "search", "thread"] | Omit = omit,
        conversation_id: str | Omit = omit,
        dedupe_across_targets: bool | Omit = omit,
        dedupe_mode: Literal["none", "first", "merge"] | Omit = omit,
        email_domains: str | Omit = omit,
        enrich_profiles: bool | Omit = omit,
        exact_phrase: str | Omit = omit,
        exclude_original_author: bool | Omit = omit,
        exclude_source: str | Omit = omit,
        exclude_words: str | Omit = omit,
        from_user: str | Omit = omit,
        geocode: str | Omit = omit,
        has_email: bool | Omit = omit,
        hashtags: str | Omit = omit,
        has_location: bool | Omit = omit,
        has_media_only: bool | Omit = omit,
        has_website: bool | Omit = omit,
        image_shows: str | Omit = omit,
        include_original_post: bool | Omit = omit,
        include_search_terms: bool | Omit = omit,
        include_target_metadata: bool | Omit = omit,
        in_reply_to_tweet_id: str | Omit = omit,
        language: str | Omit = omit,
        list_id: str | Omit = omit,
        location_contains: str | Omit = omit,
        max_depth: int | Omit = omit,
        max_followers: int | Omit = omit,
        max_following: int | Omit = omit,
        max_id: str | Omit = omit,
        max_items_per_target: int | Omit = omit,
        max_likes: int | Omit = omit,
        max_pages_per_target: int | Omit = omit,
        max_posts: int | Omit = omit,
        max_quotes: int | Omit = omit,
        max_replies: int | Omit = omit,
        max_retweets: int | Omit = omit,
        media_type: Literal["images", "videos", "gifs", "media", "links", "none"] | Omit = omit,
        mentioning: str | Omit = omit,
        min_account_age_days: int | Omit = omit,
        min_bookmarks: int | Omit = omit,
        min_faves: int | Omit = omit,
        min_followers: int | Omit = omit,
        min_following: int | Omit = omit,
        min_posts: int | Omit = omit,
        min_quotes: int | Omit = omit,
        min_replies: int | Omit = omit,
        min_retweets: int | Omit = omit,
        min_views: int | Omit = omit,
        native_retweets: bool | Omit = omit,
        near: str | Omit = omit,
        news: bool | Omit = omit,
        overlap_mode: bool | Omit = omit,
        place: str | Omit = omit,
        place_country: str | Omit = omit,
        point_radius: str | Omit = omit,
        query_type: Literal["Latest", "Top", "Both", "relevance"] | Omit = omit,
        quotes: Literal["include", "exclude", "only"] | Omit = omit,
        quotes_of_tweet_id: str | Omit = omit,
        relation_targets: Iterable[extraction_run_params.RelationTarget] | Omit = omit,
        replies: Literal["include", "exclude", "only"] | Omit = omit,
        results_limit: int | Omit = omit,
        retweets: Literal["include", "exclude", "only"] | Omit = omit,
        retweets_of_tweet_id: str | Omit = omit,
        safe: bool | Omit = omit,
        scope: Literal["all", "direct", "nested"] | Omit = omit,
        search_queries: SequenceNotStr[str] | Omit = omit,
        search_query: str | Omit = omit,
        since_date: Union[str, date] | Omit = omit,
        since_id: str | Omit = omit,
        since_time: Union[Union[str, datetime], int] | Omit = omit,
        sort: Literal["relevance", "latest", "oldest", "likes"] | Omit = omit,
        source: str | Omit = omit,
        start_cursor: str | Omit = omit,
        target_community_id: str | Omit = omit,
        target_community_ids: SequenceNotStr[str] | Omit = omit,
        target_list_id: str | Omit = omit,
        target_list_ids: SequenceNotStr[str] | Omit = omit,
        targets: SequenceNotStr[extraction_run_params.Target] | Omit = omit,
        target_space_id: str | Omit = omit,
        target_tweet_id: str | Omit = omit,
        target_tweet_ids: SequenceNotStr[str] | Omit = omit,
        target_username: str | Omit = omit,
        target_usernames: SequenceNotStr[str] | Omit = omit,
        text_only_terms: str | Omit = omit,
        topic: str | Omit = omit,
        to_user: str | Omit = omit,
        until_date: Union[str, date] | Omit = omit,
        until_time: Union[Union[str, datetime], int] | Omit = omit,
        url: str | Omit = omit,
        username_contains: str | Omit = omit,
        verified_only: bool | Omit = omit,
        verified_type: str | Omit = omit,
        within: str | Omit = omit,
        within_time: str | Omit = omit,
        idempotency_key: str | Omit = omit,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ExtractionRunResponse:
        """Starts one single-target or multi-target extraction.

        Follow waitUrl, then page
        statusUrl after completion.

        Args:
          tool_type: Identifier for the extraction tool used to run a job.

          dry_run: Estimate cost without creating an extraction.

          advanced_query: Raw advanced search query appended as-is (tweet_search_extractor)

          any_words: Any matching term or phrase (tweet_search_extractor).

          bio_contains: Match any bio term, ignoring case. Separate terms with commas or lines.

          blue_verified_only: Return only Blue-verified Tweet authors. On a tool that returns users, return
              only profiles X marks as blue verified.

          bounding_box: Geo bounding box, e.g. -74.1 40.6 -73.9 40.8 (tweet_search_extractor)

          business_email_only: Require an email the profile publishes outside free webmail, such as Gmail.

          card_name: Require Tweet cards whose name matches this value.

          cashtags: Matching cashtags (tweet_search_extractor).

          collection_strategy: Reply collection strategy.

          conversation_id: Conversation ID filter (tweet_search_extractor)

          dedupe_across_targets: Merge duplicate results across collection targets.

          dedupe_mode: Keep target duplicates, first rows, or merged overlap.

          email_domains: Require an email at one of these domains. Separate domains with commas.
              Subdomains match.

          enrich_profiles: Add each user's full profile to follower_explorer, following_explorer,
              verified_follower_explorer, people_search & repost_extractor rows. Jobs take
              longer.

          exact_phrase: Exact phrase to match (tweet_search_extractor)

          exclude_original_author: Exclude replies from the source author.

          exclude_source: X search ignores excludeSource, so an extraction with it returns unfiltered
              rows. Its answers carry `Deprecation` & `Sunset` headers. From 2027-01-15 an
              extraction with it answers 424 `search_unavailable` & charges nothing.

          exclude_words: Excluded terms or phrases (tweet_search_extractor).

          from_user: Filter by author username (tweet_search_extractor)

          geocode: X search no longer supports geocode. An extraction with it answers 424
              `search_unavailable` & charges nothing.

          has_email: Require an email the profile publishes.

          hashtags: Matching hashtags (tweet_search_extractor).

          has_location: Require a profile location.

          has_media_only: Return only replies with media.

          has_website: Require a profile website.

          image_shows: Keep only the posts whose photos show this. Use charts, screenshots,
              product_photos, memes or people, or describe it in your own words. Each post with a
              safe photo is checked, & each stored post costs 2 credits instead of its read price.
              Posts without a safe photo aren't checked, billed or stored, & a post the filter drops
              costs nothing. resultsLimit caps the posts read. Works with tools that return posts.
              Send topic or imageShows, not both.

          include_original_post: Include the source post in reply results.

          include_search_terms: Add matching search terms to collection metadata.

          include_target_metadata: Add source target metadata to each result.

          in_reply_to_tweet_id: Only replies to this tweet ID (tweet_search_extractor)

          language: Tweet or Community search language.

          list_id: Search within a list ID (tweet_search_extractor)

          location_contains: Required profile location text.

          max_depth: Maximum nested reply depth.

          max_followers: Maximum follower count for profile results.

          max_following: Maximum following count for profile results.

          max_id: Require Tweet IDs at or below this ID.

          max_items_per_target: Maximum results collected for each target.

          max_likes: Maximum Tweet like count.

          max_pages_per_target: Reply pages collected for each target.

          max_posts: Maximum post count for profile results.

          max_quotes: Maximum Tweet quote count.

          max_replies: Maximum Tweet reply count.

          max_retweets: Maximum Tweet repost count.

          media_type: Tweet or Community search media.

          mentioning: Mentions this username (tweet_search_extractor).

          min_account_age_days: Minimum profile age in days.

          min_bookmarks: Minimum Tweet bookmark count.

          min_faves: Tweet or Community search minimum likes.

          min_followers: Minimum follower count for profile results.

          min_following: Minimum following count for profile results.

          min_posts: Minimum post count for profile results.

          min_quotes: Minimum quote count threshold (tweet_search_extractor)

          min_replies: Tweet or Community search minimum replies.

          min_retweets: Tweet or Community search minimum reposts.

          min_views: Tweet or Community search minimum views.

          native_retweets: Tweet or Community search native reposts.

          near: Restrict Tweet search to this place name.

          news: X search no longer supports filter:news. An extraction with news true answers
              424 `search_unavailable` & charges nothing.

          overlap_mode: Shortcut for dedupeMode=merge.

          place: Search within a place ID (tweet_search_extractor)

          place_country: Search within a country code (tweet_search_extractor)

          point_radius: Geo point radius, e.g. -73.99 40.73 25mi (tweet_search_extractor)

          query_type: Use Top for engagement. The relevance alias maps to Top.

          quotes: Choose whether tweet search includes, excludes, or isolates quotes.

          quotes_of_tweet_id: Only quotes of this tweet ID (tweet_search_extractor)

          relation_targets: Profile relations processed within one job. Protected profiles are skipped & the
              job ends with partial_failure.

          replies: Choose whether tweet search includes, excludes, or isolates replies.

          results_limit: Maximum unique results to emit. Billing follows emitted results, not this upper
              bound.

          retweets: Choose whether tweet search includes, excludes, or isolates reposts.

          retweets_of_tweet_id: Only retweets of this tweet ID (tweet_search_extractor)

          safe: Apply safe-search filtering to Tweet results.

          scope: Reply depth scope.

          search_queries: Search queries processed as one collection job. Each follows the rules of
              searchQuery, its structured fields & 512-character limit included.

          search_query: Required for tweet_search_extractor, people_search & community_search.
              tweet_search_extractor adds the structured search fields, such as fromUser &
              minFaves, to this query. X searches up to 512 characters. A longer tweet or
              people search answers 400, counted with the added fields.

          since_date: Tweet or Community search start date.

          since_id: Require Tweet IDs above this ID.

          since_time: Reply start time as ISO 8601 or Unix seconds.

          sort: Reply result order.

          source: X search no longer supports source. An extraction with it answers 424
              `search_unavailable` & charges nothing.

          start_cursor: Resume one reply target from this cursor.

          target_community_id: Required for community_post_extractor & community_search.

          target_community_ids: Community IDs processed as one collection job.

          target_list_id: Required for list_follower_explorer, list_member_extractor &
              list_post_extractor.

          target_list_ids: List IDs processed as one collection job.

          targets: Mixed targets auto-routed within one job. Use tweet, replies, quotes, thread, or
              profile_media kinds to collect attached media. Protected profiles are skipped &
              the job ends with partial_failure.

          target_space_id: Required for space_explorer. X names a Space's hosts & speakers without counts
              or bio, so Xquik reads each one's profile. Rows carry it, & profile filters such
              as minFollowers check it.

          target_tweet_ids: Tweet IDs processed as one collection job.

          target_usernames: Usernames processed concurrently in one job. With tweet_search_extractor, each
              username collects posts. Post & media jobs skip a protected profile & end with
              partial_failure.

          text_only_terms: Collects a post only when 1 of these words or quoted phrases is in its
              text, a link, its card or a quoted post. The author's name and username don't count.

          topic: Keep only the posts about this topic, such as "the Rust programming language". Each
              post the job reads is checked, only matching posts are stored, & each stored post
              costs 2 credits instead of its read price. A post the filter drops costs nothing.
              resultsLimit caps the posts read & checked. Works with tools that return posts. Send
              topic or imageShows, not both.

          to_user: Replies to this username (tweet_search_extractor).

          until_date: Tweet or Community search end date.

          until_time: Reply end time as ISO 8601 or Unix seconds.

          url: URL substring or domain filter (tweet_search_extractor)

          username_contains: Required username text.

          verified_only: Tweet or Community search verified authors.

          verified_type: Exact profile verification type.

          within: X search no longer supports within. An extraction with it answers 424
              `search_unavailable` & charges nothing. Use near alone.

          within_time: Restrict Tweets to this recent time window.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        extra_headers = {
            **strip_not_given({"Idempotency-Key": idempotency_key}),
            **(extra_headers or dict[str, str | Omit]()),
        }
        return cast(
            ExtractionRunResponse,
            self._post(
                "/extractions",
                body=maybe_transform(
                    {
                        "tool_type": tool_type,
                        "advanced_query": advanced_query,
                        "any_words": any_words,
                        "bio_contains": bio_contains,
                        "blue_verified_only": blue_verified_only,
                        "bounding_box": bounding_box,
                        "business_email_only": business_email_only,
                        "card_name": card_name,
                        "cashtags": cashtags,
                        "collection_strategy": collection_strategy,
                        "conversation_id": conversation_id,
                        "dedupe_across_targets": dedupe_across_targets,
                        "dedupe_mode": dedupe_mode,
                        "email_domains": email_domains,
                        "enrich_profiles": enrich_profiles,
                        "exact_phrase": exact_phrase,
                        "exclude_original_author": exclude_original_author,
                        "exclude_source": exclude_source,
                        "exclude_words": exclude_words,
                        "from_user": from_user,
                        "geocode": geocode,
                        "has_email": has_email,
                        "hashtags": hashtags,
                        "has_location": has_location,
                        "has_media_only": has_media_only,
                        "has_website": has_website,
                        "image_shows": image_shows,
                        "include_original_post": include_original_post,
                        "include_search_terms": include_search_terms,
                        "include_target_metadata": include_target_metadata,
                        "in_reply_to_tweet_id": in_reply_to_tweet_id,
                        "language": language,
                        "list_id": list_id,
                        "location_contains": location_contains,
                        "max_depth": max_depth,
                        "max_followers": max_followers,
                        "max_following": max_following,
                        "max_id": max_id,
                        "max_items_per_target": max_items_per_target,
                        "max_likes": max_likes,
                        "max_pages_per_target": max_pages_per_target,
                        "max_posts": max_posts,
                        "max_quotes": max_quotes,
                        "max_replies": max_replies,
                        "max_retweets": max_retweets,
                        "media_type": media_type,
                        "mentioning": mentioning,
                        "min_account_age_days": min_account_age_days,
                        "min_bookmarks": min_bookmarks,
                        "min_faves": min_faves,
                        "min_followers": min_followers,
                        "min_following": min_following,
                        "min_posts": min_posts,
                        "min_quotes": min_quotes,
                        "min_replies": min_replies,
                        "min_retweets": min_retweets,
                        "min_views": min_views,
                        "native_retweets": native_retweets,
                        "near": near,
                        "news": news,
                        "overlap_mode": overlap_mode,
                        "place": place,
                        "place_country": place_country,
                        "point_radius": point_radius,
                        "query_type": query_type,
                        "quotes": quotes,
                        "quotes_of_tweet_id": quotes_of_tweet_id,
                        "relation_targets": relation_targets,
                        "replies": replies,
                        "results_limit": results_limit,
                        "retweets": retweets,
                        "retweets_of_tweet_id": retweets_of_tweet_id,
                        "safe": safe,
                        "scope": scope,
                        "search_queries": search_queries,
                        "search_query": search_query,
                        "since_date": since_date,
                        "since_id": since_id,
                        "since_time": since_time,
                        "sort": sort,
                        "source": source,
                        "start_cursor": start_cursor,
                        "target_community_id": target_community_id,
                        "target_community_ids": target_community_ids,
                        "target_list_id": target_list_id,
                        "target_list_ids": target_list_ids,
                        "targets": targets,
                        "target_space_id": target_space_id,
                        "target_tweet_id": target_tweet_id,
                        "target_tweet_ids": target_tweet_ids,
                        "target_username": target_username,
                        "target_usernames": target_usernames,
                        "text_only_terms": text_only_terms,
                        "topic": topic,
                        "to_user": to_user,
                        "until_date": until_date,
                        "until_time": until_time,
                        "url": url,
                        "username_contains": username_contains,
                        "verified_only": verified_only,
                        "verified_type": verified_type,
                        "within": within,
                        "within_time": within_time,
                    },
                    extraction_run_params.ExtractionRunParams,
                ),
                options=make_request_options(
                    extra_headers=extra_headers,
                    extra_query=extra_query,
                    extra_body=extra_body,
                    timeout=timeout,
                    query=maybe_transform({"dry_run": dry_run}, extraction_run_params.ExtractionRunParams),
                ),
                cast_to=cast(Any, ExtractionRunResponse),
            ),
        )


class AsyncExtractionsResource(AsyncAPIResource):
    """Saved or bulk data extraction (23 tool types)"""

    @cached_property
    def with_raw_response(self) -> AsyncExtractionsResourceWithRawResponse:
        """
        Prefix for any HTTP method call that returns the raw response object instead of the parsed content.

        For more information, see https://www.github.com/Xquik-dev/x-twitter-scraper-python#accessing-raw-response-data
        """
        return AsyncExtractionsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncExtractionsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/Xquik-dev/x-twitter-scraper-python#with_streaming_response
        """
        return AsyncExtractionsResourceWithStreamingResponse(self)

    async def retrieve(
        self,
        id: str,
        *,
        cursor: str | Omit = omit,
        field_style: Literal["source", "camelCase", "snake_case"] | Omit = omit,
        include_raw: bool | Omit = omit,
        limit: int | Omit = omit,
        output_mode: Literal["compact", "full", "raw"] | Omit = omit,
        output_preset: Literal["nested", "flat"] | Omit = omit,
        wait: int | Omit = omit,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ExtractionRetrieveResponse:
        """Returns status and up to 10,000 results.

        Follow nextCursor when hasMore is true.

        Args:
          cursor: Previous nextCursor. The after alias also works. Offset pagination is not
              supported.

          field_style: Preserve source keys or convert result field names.

          include_raw: Use outputMode=raw instead.

          limit: Maximum results per page (1-10000, default 100).

          output_mode: Use compact for core fields and tweet counts, full for nested enrichment, or raw
              for a source copy.

          output_preset: Keep enrichment nested or merge it into each result.

          wait: Wait up to this many seconds when the job is active.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return await self._get(
            path_template("/extractions/{id}", id=id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {
                        "cursor": cursor,
                        "field_style": field_style,
                        "include_raw": include_raw,
                        "limit": limit,
                        "output_mode": output_mode,
                        "output_preset": output_preset,
                        "wait": wait,
                    },
                    extraction_retrieve_params.ExtractionRetrieveParams,
                ),
            ),
            cast_to=ExtractionRetrieveResponse,
        )

    async def list(
        self,
        *,
        cursor: str | Omit = omit,
        limit: int | Omit = omit,
        status: Literal["pending", "running", "canceled", "completed", "failed"] | Omit = omit,
        tool_type: Literal[
            "article_extractor",
            "community_extractor",
            "community_moderator_explorer",
            "community_post_extractor",
            "community_search",
            "favoriters",
            "follower_explorer",
            "following_explorer",
            "list_follower_explorer",
            "list_member_extractor",
            "list_post_extractor",
            "mention_extractor",
            "people_search",
            "post_extractor",
            "quote_extractor",
            "reply_extractor",
            "repost_extractor",
            "space_explorer",
            "thread_extractor",
            "tweet_search_extractor",
            "user_affiliates",
            "user_likes",
            "user_media",
            "verified_follower_explorer",
        ]
        | Omit = omit,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ExtractionListResponse:
        """
        Returns extraction jobs with status and result counts.

        Args:
          cursor: Previous nextCursor. The after alias also works. Offset pagination is not
              supported.

          limit: Maximum items per page: 1 to 100, default 50. Credits can reduce paid results.
              With none affordable, it returns 402 insufficient_credits.

          status: Filter by job status

          tool_type: Filter by extraction tool type

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._get(
            "/extractions",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {
                        "cursor": cursor,
                        "limit": limit,
                        "status": status,
                        "tool_type": tool_type,
                    },
                    extraction_list_params.ExtractionListParams,
                ),
            ),
            cast_to=ExtractionListResponse,
        )

    async def cancel(
        self,
        id: str,
        *,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ExtractionCancelResponse:
        """
        Cancels an active extraction without charging or saving rows.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return await self._delete(
            path_template("/extractions/{id}", id=id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=ExtractionCancelResponse,
        )

    async def estimate_cost(
        self,
        *,
        tool_type: Literal[
            "article_extractor",
            "community_extractor",
            "community_moderator_explorer",
            "community_post_extractor",
            "community_search",
            "favoriters",
            "follower_explorer",
            "following_explorer",
            "list_follower_explorer",
            "list_member_extractor",
            "list_post_extractor",
            "mention_extractor",
            "people_search",
            "post_extractor",
            "quote_extractor",
            "reply_extractor",
            "repost_extractor",
            "space_explorer",
            "thread_extractor",
            "tweet_search_extractor",
            "user_affiliates",
            "user_likes",
            "user_media",
            "verified_follower_explorer",
        ],
        advanced_query: str | Omit = omit,
        any_words: str | Omit = omit,
        bio_contains: str | Omit = omit,
        blue_verified_only: bool | Omit = omit,
        bounding_box: str | Omit = omit,
        business_email_only: bool | Omit = omit,
        card_name: str | Omit = omit,
        cashtags: str | Omit = omit,
        collection_strategy: Literal["auto", "complete", "direct", "search", "thread"] | Omit = omit,
        conversation_id: str | Omit = omit,
        dedupe_across_targets: bool | Omit = omit,
        dedupe_mode: Literal["none", "first", "merge"] | Omit = omit,
        email_domains: str | Omit = omit,
        enrich_profiles: bool | Omit = omit,
        exact_phrase: str | Omit = omit,
        exclude_original_author: bool | Omit = omit,
        exclude_source: str | Omit = omit,
        exclude_words: str | Omit = omit,
        from_user: str | Omit = omit,
        geocode: str | Omit = omit,
        has_email: bool | Omit = omit,
        hashtags: str | Omit = omit,
        has_location: bool | Omit = omit,
        has_media_only: bool | Omit = omit,
        has_website: bool | Omit = omit,
        image_shows: str | Omit = omit,
        include_original_post: bool | Omit = omit,
        include_search_terms: bool | Omit = omit,
        include_target_metadata: bool | Omit = omit,
        in_reply_to_tweet_id: str | Omit = omit,
        language: str | Omit = omit,
        list_id: str | Omit = omit,
        location_contains: str | Omit = omit,
        max_depth: int | Omit = omit,
        max_followers: int | Omit = omit,
        max_following: int | Omit = omit,
        max_id: str | Omit = omit,
        max_items_per_target: int | Omit = omit,
        max_likes: int | Omit = omit,
        max_pages_per_target: int | Omit = omit,
        max_posts: int | Omit = omit,
        max_quotes: int | Omit = omit,
        max_replies: int | Omit = omit,
        max_retweets: int | Omit = omit,
        media_type: Literal["images", "videos", "gifs", "media", "links", "none"] | Omit = omit,
        mentioning: str | Omit = omit,
        min_account_age_days: int | Omit = omit,
        min_bookmarks: int | Omit = omit,
        min_faves: int | Omit = omit,
        min_followers: int | Omit = omit,
        min_following: int | Omit = omit,
        min_posts: int | Omit = omit,
        min_quotes: int | Omit = omit,
        min_replies: int | Omit = omit,
        min_retweets: int | Omit = omit,
        min_views: int | Omit = omit,
        native_retweets: bool | Omit = omit,
        near: str | Omit = omit,
        news: bool | Omit = omit,
        overlap_mode: bool | Omit = omit,
        place: str | Omit = omit,
        place_country: str | Omit = omit,
        point_radius: str | Omit = omit,
        query_type: Literal["Latest", "Top", "Both", "relevance"] | Omit = omit,
        quotes: Literal["include", "exclude", "only"] | Omit = omit,
        quotes_of_tweet_id: str | Omit = omit,
        relation_targets: Iterable[extraction_estimate_cost_params.RelationTarget] | Omit = omit,
        replies: Literal["include", "exclude", "only"] | Omit = omit,
        results_limit: int | Omit = omit,
        retweets: Literal["include", "exclude", "only"] | Omit = omit,
        retweets_of_tweet_id: str | Omit = omit,
        safe: bool | Omit = omit,
        scope: Literal["all", "direct", "nested"] | Omit = omit,
        search_queries: SequenceNotStr[str] | Omit = omit,
        search_query: str | Omit = omit,
        since_date: Union[str, date] | Omit = omit,
        since_id: str | Omit = omit,
        since_time: Union[Union[str, datetime], int] | Omit = omit,
        sort: Literal["relevance", "latest", "oldest", "likes"] | Omit = omit,
        source: str | Omit = omit,
        start_cursor: str | Omit = omit,
        target_community_id: str | Omit = omit,
        target_community_ids: SequenceNotStr[str] | Omit = omit,
        target_list_id: str | Omit = omit,
        target_list_ids: SequenceNotStr[str] | Omit = omit,
        targets: SequenceNotStr[extraction_estimate_cost_params.Target] | Omit = omit,
        target_space_id: str | Omit = omit,
        target_tweet_id: str | Omit = omit,
        target_tweet_ids: SequenceNotStr[str] | Omit = omit,
        target_username: str | Omit = omit,
        target_usernames: SequenceNotStr[str] | Omit = omit,
        text_only_terms: str | Omit = omit,
        topic: str | Omit = omit,
        to_user: str | Omit = omit,
        until_date: Union[str, date] | Omit = omit,
        until_time: Union[Union[str, datetime], int] | Omit = omit,
        url: str | Omit = omit,
        username_contains: str | Omit = omit,
        verified_only: bool | Omit = omit,
        verified_type: str | Omit = omit,
        within: str | Omit = omit,
        within_time: str | Omit = omit,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ExtractionEstimateCostResponse:
        """
        Estimates extraction cost without creating a job.

        Args:
          tool_type: Identifier for the extraction tool used to run a job.

          advanced_query: Raw advanced search query appended as-is (tweet_search_extractor)

          any_words: Any matching term or phrase (tweet_search_extractor).

          bio_contains: Match any bio term, ignoring case. Separate terms with commas or lines.

          blue_verified_only: Return only Blue-verified Tweet authors. On a tool that returns users, return
              only profiles X marks as blue verified.

          bounding_box: Geo bounding box, e.g. -74.1 40.6 -73.9 40.8 (tweet_search_extractor)

          business_email_only: Require an email the profile publishes outside free webmail, such as Gmail.

          card_name: Require Tweet cards whose name matches this value.

          cashtags: Matching cashtags (tweet_search_extractor).

          collection_strategy: Reply collection strategy.

          conversation_id: Conversation ID filter (tweet_search_extractor)

          dedupe_across_targets: Merge duplicate results across collection targets.

          dedupe_mode: Keep target duplicates, first rows, or merged overlap.

          email_domains: Require an email at one of these domains. Separate domains with commas.
              Subdomains match.

          enrich_profiles: Add each user's full profile to follower_explorer, following_explorer,
              verified_follower_explorer, people_search & repost_extractor rows. Jobs take
              longer.

          exact_phrase: Exact phrase to match (tweet_search_extractor)

          exclude_original_author: Exclude replies from the source author.

          exclude_source: X search ignores excludeSource, so an extraction with it returns unfiltered
              rows. Its answers carry `Deprecation` & `Sunset` headers. From 2027-01-15 an
              extraction with it answers 424 `search_unavailable` & charges nothing.

          exclude_words: Excluded terms or phrases (tweet_search_extractor).

          from_user: Filter by author username (tweet_search_extractor)

          geocode: X search no longer supports geocode. An extraction with it answers 424
              `search_unavailable` & charges nothing.

          has_email: Require an email the profile publishes.

          hashtags: Matching hashtags (tweet_search_extractor).

          has_location: Require a profile location.

          has_media_only: Return only replies with media.

          has_website: Require a profile website.

          image_shows: Keep only the posts whose photos show this. Use charts, screenshots,
              product_photos, memes or people, or describe it in your own words. Each post with a
              safe photo is checked, & each stored post costs 2 credits instead of its read price.
              Posts without a safe photo aren't checked, billed or stored, & a post the filter drops
              costs nothing. resultsLimit caps the posts read. Works with tools that return posts.
              Send topic or imageShows, not both.

          include_original_post: Include the source post in reply results.

          include_search_terms: Add matching search terms to collection metadata.

          include_target_metadata: Add source target metadata to each result.

          in_reply_to_tweet_id: Only replies to this tweet ID (tweet_search_extractor)

          language: Tweet or Community search language.

          list_id: Search within a list ID (tweet_search_extractor)

          location_contains: Required profile location text.

          max_depth: Maximum nested reply depth.

          max_followers: Maximum follower count for profile results.

          max_following: Maximum following count for profile results.

          max_id: Require Tweet IDs at or below this ID.

          max_items_per_target: Maximum results collected for each target.

          max_likes: Maximum Tweet like count.

          max_pages_per_target: Reply pages collected for each target.

          max_posts: Maximum post count for profile results.

          max_quotes: Maximum Tweet quote count.

          max_replies: Maximum Tweet reply count.

          max_retweets: Maximum Tweet repost count.

          media_type: Tweet or Community search media.

          mentioning: Mentions this username (tweet_search_extractor).

          min_account_age_days: Minimum profile age in days.

          min_bookmarks: Minimum Tweet bookmark count.

          min_faves: Tweet or Community search minimum likes.

          min_followers: Minimum follower count for profile results.

          min_following: Minimum following count for profile results.

          min_posts: Minimum post count for profile results.

          min_quotes: Minimum quote count threshold (tweet_search_extractor)

          min_replies: Tweet or Community search minimum replies.

          min_retweets: Tweet or Community search minimum reposts.

          min_views: Tweet or Community search minimum views.

          native_retweets: Tweet or Community search native reposts.

          near: Restrict Tweet search to this place name.

          news: X search no longer supports filter:news. An extraction with news true answers
              424 `search_unavailable` & charges nothing.

          overlap_mode: Shortcut for dedupeMode=merge.

          place: Search within a place ID (tweet_search_extractor)

          place_country: Search within a country code (tweet_search_extractor)

          point_radius: Geo point radius, e.g. -73.99 40.73 25mi (tweet_search_extractor)

          query_type: Use Top for engagement. The relevance alias maps to Top.

          quotes: Choose whether tweet search includes, excludes, or isolates quotes.

          quotes_of_tweet_id: Only quotes of this tweet ID (tweet_search_extractor)

          relation_targets: Profile relations processed within one job. Protected profiles are skipped & the
              job ends with partial_failure.

          replies: Choose whether tweet search includes, excludes, or isolates replies.

          results_limit: Maximum unique results to emit. Billing follows emitted results, not this upper
              bound.

          retweets: Choose whether tweet search includes, excludes, or isolates reposts.

          retweets_of_tweet_id: Only retweets of this tweet ID (tweet_search_extractor)

          safe: Apply safe-search filtering to Tweet results.

          scope: Reply depth scope.

          search_queries: Search queries processed as one collection job. Each follows the rules of
              searchQuery, its structured fields & 512-character limit included.

          search_query: Required for tweet_search_extractor, people_search & community_search.
              tweet_search_extractor adds the structured search fields, such as fromUser &
              minFaves, to this query. X searches up to 512 characters. A longer tweet or
              people search answers 400, counted with the added fields.

          since_date: Tweet or Community search start date.

          since_id: Require Tweet IDs above this ID.

          since_time: Reply start time as ISO 8601 or Unix seconds.

          sort: Reply result order.

          source: X search no longer supports source. An extraction with it answers 424
              `search_unavailable` & charges nothing.

          start_cursor: Resume one reply target from this cursor.

          target_community_id: Required for community_post_extractor & community_search.

          target_community_ids: Community IDs processed as one collection job.

          target_list_id: Required for list_follower_explorer, list_member_extractor &
              list_post_extractor.

          target_list_ids: List IDs processed as one collection job.

          targets: Mixed targets auto-routed within one job. Use tweet, replies, quotes, thread, or
              profile_media kinds to collect attached media. Protected profiles are skipped &
              the job ends with partial_failure.

          target_space_id: Required for space_explorer. X names a Space's hosts & speakers without counts
              or bio, so Xquik reads each one's profile. Rows carry it, & profile filters such
              as minFollowers check it.

          target_tweet_ids: Tweet IDs processed as one collection job.

          target_usernames: Usernames processed concurrently in one job. With tweet_search_extractor, each
              username collects posts. Post & media jobs skip a protected profile & end with
              partial_failure.

          text_only_terms: Collects a post only when 1 of these words or quoted phrases is in its
              text, a link, its card or a quoted post. The author's name and username don't count.

          topic: Keep only the posts about this topic, such as "the Rust programming language". Each
              post the job reads is checked, only matching posts are stored, & each stored post
              costs 2 credits instead of its read price. A post the filter drops costs nothing.
              resultsLimit caps the posts read & checked. Works with tools that return posts. Send
              topic or imageShows, not both.

          to_user: Replies to this username (tweet_search_extractor).

          until_date: Tweet or Community search end date.

          until_time: Reply end time as ISO 8601 or Unix seconds.

          url: URL substring or domain filter (tweet_search_extractor)

          username_contains: Required username text.

          verified_only: Tweet or Community search verified authors.

          verified_type: Exact profile verification type.

          within: X search no longer supports within. An extraction with it answers 424
              `search_unavailable` & charges nothing. Use near alone.

          within_time: Restrict Tweets to this recent time window.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._post(
            "/extractions/estimate",
            body=await async_maybe_transform(
                {
                    "tool_type": tool_type,
                    "advanced_query": advanced_query,
                    "any_words": any_words,
                    "bio_contains": bio_contains,
                    "blue_verified_only": blue_verified_only,
                    "bounding_box": bounding_box,
                    "business_email_only": business_email_only,
                    "card_name": card_name,
                    "cashtags": cashtags,
                    "collection_strategy": collection_strategy,
                    "conversation_id": conversation_id,
                    "dedupe_across_targets": dedupe_across_targets,
                    "dedupe_mode": dedupe_mode,
                    "email_domains": email_domains,
                    "enrich_profiles": enrich_profiles,
                    "exact_phrase": exact_phrase,
                    "exclude_original_author": exclude_original_author,
                    "exclude_source": exclude_source,
                    "exclude_words": exclude_words,
                    "from_user": from_user,
                    "geocode": geocode,
                    "has_email": has_email,
                    "hashtags": hashtags,
                    "has_location": has_location,
                    "has_media_only": has_media_only,
                    "has_website": has_website,
                    "image_shows": image_shows,
                    "include_original_post": include_original_post,
                    "include_search_terms": include_search_terms,
                    "include_target_metadata": include_target_metadata,
                    "in_reply_to_tweet_id": in_reply_to_tweet_id,
                    "language": language,
                    "list_id": list_id,
                    "location_contains": location_contains,
                    "max_depth": max_depth,
                    "max_followers": max_followers,
                    "max_following": max_following,
                    "max_id": max_id,
                    "max_items_per_target": max_items_per_target,
                    "max_likes": max_likes,
                    "max_pages_per_target": max_pages_per_target,
                    "max_posts": max_posts,
                    "max_quotes": max_quotes,
                    "max_replies": max_replies,
                    "max_retweets": max_retweets,
                    "media_type": media_type,
                    "mentioning": mentioning,
                    "min_account_age_days": min_account_age_days,
                    "min_bookmarks": min_bookmarks,
                    "min_faves": min_faves,
                    "min_followers": min_followers,
                    "min_following": min_following,
                    "min_posts": min_posts,
                    "min_quotes": min_quotes,
                    "min_replies": min_replies,
                    "min_retweets": min_retweets,
                    "min_views": min_views,
                    "native_retweets": native_retweets,
                    "near": near,
                    "news": news,
                    "overlap_mode": overlap_mode,
                    "place": place,
                    "place_country": place_country,
                    "point_radius": point_radius,
                    "query_type": query_type,
                    "quotes": quotes,
                    "quotes_of_tweet_id": quotes_of_tweet_id,
                    "relation_targets": relation_targets,
                    "replies": replies,
                    "results_limit": results_limit,
                    "retweets": retweets,
                    "retweets_of_tweet_id": retweets_of_tweet_id,
                    "safe": safe,
                    "scope": scope,
                    "search_queries": search_queries,
                    "search_query": search_query,
                    "since_date": since_date,
                    "since_id": since_id,
                    "since_time": since_time,
                    "sort": sort,
                    "source": source,
                    "start_cursor": start_cursor,
                    "target_community_id": target_community_id,
                    "target_community_ids": target_community_ids,
                    "target_list_id": target_list_id,
                    "target_list_ids": target_list_ids,
                    "targets": targets,
                    "target_space_id": target_space_id,
                    "target_tweet_id": target_tweet_id,
                    "target_tweet_ids": target_tweet_ids,
                    "target_username": target_username,
                    "target_usernames": target_usernames,
                    "text_only_terms": text_only_terms,
                    "topic": topic,
                    "to_user": to_user,
                    "until_date": until_date,
                    "until_time": until_time,
                    "url": url,
                    "username_contains": username_contains,
                    "verified_only": verified_only,
                    "verified_type": verified_type,
                    "within": within,
                    "within_time": within_time,
                },
                extraction_estimate_cost_params.ExtractionEstimateCostParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=ExtractionEstimateCostResponse,
        )

    async def export_results(
        self,
        id: str,
        *,
        format: Literal["csv", "html", "json", "md", "md-document", "pdf", "txt", "xlsx"],
        business_email_only: bool | Omit = omit,
        change: Literal["added", "removed"] | Omit = omit,
        compare: str | Omit = omit,
        email_domains: str | Omit = omit,
        has_description: bool | Omit = omit,
        has_email: bool | Omit = omit,
        has_location: bool | Omit = omit,
        has_media: bool | Omit = omit,
        has_website: bool | Omit = omit,
        hide_fake: bool | Omit = omit,
        hide_inactive: bool | Omit = omit,
        joined_since: Union[str, date] | Omit = omit,
        joined_until: Union[str, date] | Omit = omit,
        lang: str | Omit = omit,
        location: str | Omit = omit,
        max_followers: int | Omit = omit,
        max_following: int | Omit = omit,
        max_posts: int | Omit = omit,
        min_followers: int | Omit = omit,
        min_following: int | Omit = omit,
        min_likes: int | Omit = omit,
        min_posts: int | Omit = omit,
        min_replies: int | Omit = omit,
        min_retweets: int | Omit = omit,
        min_views: int | Omit = omit,
        search: str | Omit = omit,
        since_date: Union[str, date] | Omit = omit,
        until_date: Union[str, date] | Omit = omit,
        verified: bool | Omit = omit,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncBinaryAPIResponse:
        """Downloads completed extraction results in the requested format.

        JSON rows also
        keep each result's nested `enrichmentData`, as `GET /extractions/{id}` returns
        it.

        Args:
          format: Export file format

          business_email_only: Require an email outside free webmail, such as Gmail, in the row's Email column.

          change: With compare, `added` keeps this run's new rows and `removed` keeps the earlier
              run's rows that this run lacks. The default is `added`. A run of another account
              ignores it.

          compare: ID of another run of this tool. For an earlier whole run of the same account, the
              export holds only the rows that differ. For a run of another account, it holds only
              this run's rows that the other run also lists.

          email_domains: Require the row's email at one of these domains. Separate domains with commas.
              Subdomains match.

          has_description: Require a non-empty description.

          has_email: Require an email in the row's Email column.

          has_location: Require a non-empty location.

          has_media: Require media.

          has_website: Require a website on the profile.

          hide_fake: Drop accounts with at least 3 of these signs. No posts, a default picture, an
              empty bio, or following at least 100 accounts and 10 times their followers.

          hide_inactive: Drop accounts with under 1 post a month since joining that are at least 180
              days old.

          joined_since: Keep accounts that joined X on this UTC day or later.

          joined_until: Keep accounts that joined X before this UTC day.

          lang: Filter by language code.

          location: Keep accounts whose location contains this text.

          max_followers: Maximum follower count.

          max_following: Maximum following count.

          max_posts: Maximum post count.

          min_followers: Minimum follower count.

          min_following: Minimum following count.

          min_likes: Minimum like count.

          min_posts: Minimum post count.

          min_replies: Minimum reply count.

          min_retweets: Minimum repost count.

          min_views: Minimum view count.

          search: Search exported result text.

          since_date: Include results on or after this date, from 00:00 UTC. An ISO 8601 time starts
              at that instant. Results without a post date are left out. An empty value sets
              no filter.

          until_date: Include results on or before this date, inclusive, through 23:59:59 UTC. An ISO
              8601 time ends at that instant. Results without a post date are left out. An
              empty value sets no filter.

          verified: Filter by verified status.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        extra_headers = {"Accept": "application/octet-stream", **(extra_headers or dict[str, str | Omit]())}
        return await self._get(
            path_template("/extractions/{id}/export", id=id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {
                        "format": format,
                        "business_email_only": business_email_only,
                        "change": change,
                        "compare": compare,
                        "email_domains": email_domains,
                        "has_description": has_description,
                        "has_email": has_email,
                        "has_location": has_location,
                        "has_media": has_media,
                        "has_website": has_website,
                        "hide_fake": hide_fake,
                        "hide_inactive": hide_inactive,
                        "joined_since": joined_since,
                        "joined_until": joined_until,
                        "lang": lang,
                        "location": location,
                        "max_followers": max_followers,
                        "max_following": max_following,
                        "max_posts": max_posts,
                        "min_followers": min_followers,
                        "min_following": min_following,
                        "min_likes": min_likes,
                        "min_posts": min_posts,
                        "min_replies": min_replies,
                        "min_retweets": min_retweets,
                        "min_views": min_views,
                        "search": search,
                        "since_date": since_date,
                        "until_date": until_date,
                        "verified": verified,
                    },
                    extraction_export_results_params.ExtractionExportResultsParams,
                ),
            ),
            cast_to=AsyncBinaryAPIResponse,
        )

    async def run(
        self,
        *,
        tool_type: Literal[
            "article_extractor",
            "community_extractor",
            "community_moderator_explorer",
            "community_post_extractor",
            "community_search",
            "favoriters",
            "follower_explorer",
            "following_explorer",
            "list_follower_explorer",
            "list_member_extractor",
            "list_post_extractor",
            "mention_extractor",
            "people_search",
            "post_extractor",
            "quote_extractor",
            "reply_extractor",
            "repost_extractor",
            "space_explorer",
            "thread_extractor",
            "tweet_search_extractor",
            "user_affiliates",
            "user_likes",
            "user_media",
            "verified_follower_explorer",
        ],
        dry_run: bool | Omit = omit,
        advanced_query: str | Omit = omit,
        any_words: str | Omit = omit,
        bio_contains: str | Omit = omit,
        blue_verified_only: bool | Omit = omit,
        bounding_box: str | Omit = omit,
        business_email_only: bool | Omit = omit,
        card_name: str | Omit = omit,
        cashtags: str | Omit = omit,
        collection_strategy: Literal["auto", "complete", "direct", "search", "thread"] | Omit = omit,
        conversation_id: str | Omit = omit,
        dedupe_across_targets: bool | Omit = omit,
        dedupe_mode: Literal["none", "first", "merge"] | Omit = omit,
        email_domains: str | Omit = omit,
        enrich_profiles: bool | Omit = omit,
        exact_phrase: str | Omit = omit,
        exclude_original_author: bool | Omit = omit,
        exclude_source: str | Omit = omit,
        exclude_words: str | Omit = omit,
        from_user: str | Omit = omit,
        geocode: str | Omit = omit,
        has_email: bool | Omit = omit,
        hashtags: str | Omit = omit,
        has_location: bool | Omit = omit,
        has_media_only: bool | Omit = omit,
        has_website: bool | Omit = omit,
        image_shows: str | Omit = omit,
        include_original_post: bool | Omit = omit,
        include_search_terms: bool | Omit = omit,
        include_target_metadata: bool | Omit = omit,
        in_reply_to_tweet_id: str | Omit = omit,
        language: str | Omit = omit,
        list_id: str | Omit = omit,
        location_contains: str | Omit = omit,
        max_depth: int | Omit = omit,
        max_followers: int | Omit = omit,
        max_following: int | Omit = omit,
        max_id: str | Omit = omit,
        max_items_per_target: int | Omit = omit,
        max_likes: int | Omit = omit,
        max_pages_per_target: int | Omit = omit,
        max_posts: int | Omit = omit,
        max_quotes: int | Omit = omit,
        max_replies: int | Omit = omit,
        max_retweets: int | Omit = omit,
        media_type: Literal["images", "videos", "gifs", "media", "links", "none"] | Omit = omit,
        mentioning: str | Omit = omit,
        min_account_age_days: int | Omit = omit,
        min_bookmarks: int | Omit = omit,
        min_faves: int | Omit = omit,
        min_followers: int | Omit = omit,
        min_following: int | Omit = omit,
        min_posts: int | Omit = omit,
        min_quotes: int | Omit = omit,
        min_replies: int | Omit = omit,
        min_retweets: int | Omit = omit,
        min_views: int | Omit = omit,
        native_retweets: bool | Omit = omit,
        near: str | Omit = omit,
        news: bool | Omit = omit,
        overlap_mode: bool | Omit = omit,
        place: str | Omit = omit,
        place_country: str | Omit = omit,
        point_radius: str | Omit = omit,
        query_type: Literal["Latest", "Top", "Both", "relevance"] | Omit = omit,
        quotes: Literal["include", "exclude", "only"] | Omit = omit,
        quotes_of_tweet_id: str | Omit = omit,
        relation_targets: Iterable[extraction_run_params.RelationTarget] | Omit = omit,
        replies: Literal["include", "exclude", "only"] | Omit = omit,
        results_limit: int | Omit = omit,
        retweets: Literal["include", "exclude", "only"] | Omit = omit,
        retweets_of_tweet_id: str | Omit = omit,
        safe: bool | Omit = omit,
        scope: Literal["all", "direct", "nested"] | Omit = omit,
        search_queries: SequenceNotStr[str] | Omit = omit,
        search_query: str | Omit = omit,
        since_date: Union[str, date] | Omit = omit,
        since_id: str | Omit = omit,
        since_time: Union[Union[str, datetime], int] | Omit = omit,
        sort: Literal["relevance", "latest", "oldest", "likes"] | Omit = omit,
        source: str | Omit = omit,
        start_cursor: str | Omit = omit,
        target_community_id: str | Omit = omit,
        target_community_ids: SequenceNotStr[str] | Omit = omit,
        target_list_id: str | Omit = omit,
        target_list_ids: SequenceNotStr[str] | Omit = omit,
        targets: SequenceNotStr[extraction_run_params.Target] | Omit = omit,
        target_space_id: str | Omit = omit,
        target_tweet_id: str | Omit = omit,
        target_tweet_ids: SequenceNotStr[str] | Omit = omit,
        target_username: str | Omit = omit,
        target_usernames: SequenceNotStr[str] | Omit = omit,
        text_only_terms: str | Omit = omit,
        topic: str | Omit = omit,
        to_user: str | Omit = omit,
        until_date: Union[str, date] | Omit = omit,
        until_time: Union[Union[str, datetime], int] | Omit = omit,
        url: str | Omit = omit,
        username_contains: str | Omit = omit,
        verified_only: bool | Omit = omit,
        verified_type: str | Omit = omit,
        within: str | Omit = omit,
        within_time: str | Omit = omit,
        idempotency_key: str | Omit = omit,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ExtractionRunResponse:
        """Starts one single-target or multi-target extraction.

        Follow waitUrl, then page
        statusUrl after completion.

        Args:
          tool_type: Identifier for the extraction tool used to run a job.

          dry_run: Estimate cost without creating an extraction.

          advanced_query: Raw advanced search query appended as-is (tweet_search_extractor)

          any_words: Any matching term or phrase (tweet_search_extractor).

          bio_contains: Match any bio term, ignoring case. Separate terms with commas or lines.

          blue_verified_only: Return only Blue-verified Tweet authors. On a tool that returns users, return
              only profiles X marks as blue verified.

          bounding_box: Geo bounding box, e.g. -74.1 40.6 -73.9 40.8 (tweet_search_extractor)

          business_email_only: Require an email the profile publishes outside free webmail, such as Gmail.

          card_name: Require Tweet cards whose name matches this value.

          cashtags: Matching cashtags (tweet_search_extractor).

          collection_strategy: Reply collection strategy.

          conversation_id: Conversation ID filter (tweet_search_extractor)

          dedupe_across_targets: Merge duplicate results across collection targets.

          dedupe_mode: Keep target duplicates, first rows, or merged overlap.

          email_domains: Require an email at one of these domains. Separate domains with commas.
              Subdomains match.

          enrich_profiles: Add each user's full profile to follower_explorer, following_explorer,
              verified_follower_explorer, people_search & repost_extractor rows. Jobs take
              longer.

          exact_phrase: Exact phrase to match (tweet_search_extractor)

          exclude_original_author: Exclude replies from the source author.

          exclude_source: X search ignores excludeSource, so an extraction with it returns unfiltered
              rows. Its answers carry `Deprecation` & `Sunset` headers. From 2027-01-15 an
              extraction with it answers 424 `search_unavailable` & charges nothing.

          exclude_words: Excluded terms or phrases (tweet_search_extractor).

          from_user: Filter by author username (tweet_search_extractor)

          geocode: X search no longer supports geocode. An extraction with it answers 424
              `search_unavailable` & charges nothing.

          has_email: Require an email the profile publishes.

          hashtags: Matching hashtags (tweet_search_extractor).

          has_location: Require a profile location.

          has_media_only: Return only replies with media.

          has_website: Require a profile website.

          image_shows: Keep only the posts whose photos show this. Use charts, screenshots,
              product_photos, memes or people, or describe it in your own words. Each post with a
              safe photo is checked, & each stored post costs 2 credits instead of its read price.
              Posts without a safe photo aren't checked, billed or stored, & a post the filter drops
              costs nothing. resultsLimit caps the posts read. Works with tools that return posts.
              Send topic or imageShows, not both.

          include_original_post: Include the source post in reply results.

          include_search_terms: Add matching search terms to collection metadata.

          include_target_metadata: Add source target metadata to each result.

          in_reply_to_tweet_id: Only replies to this tweet ID (tweet_search_extractor)

          language: Tweet or Community search language.

          list_id: Search within a list ID (tweet_search_extractor)

          location_contains: Required profile location text.

          max_depth: Maximum nested reply depth.

          max_followers: Maximum follower count for profile results.

          max_following: Maximum following count for profile results.

          max_id: Require Tweet IDs at or below this ID.

          max_items_per_target: Maximum results collected for each target.

          max_likes: Maximum Tweet like count.

          max_pages_per_target: Reply pages collected for each target.

          max_posts: Maximum post count for profile results.

          max_quotes: Maximum Tweet quote count.

          max_replies: Maximum Tweet reply count.

          max_retweets: Maximum Tweet repost count.

          media_type: Tweet or Community search media.

          mentioning: Mentions this username (tweet_search_extractor).

          min_account_age_days: Minimum profile age in days.

          min_bookmarks: Minimum Tweet bookmark count.

          min_faves: Tweet or Community search minimum likes.

          min_followers: Minimum follower count for profile results.

          min_following: Minimum following count for profile results.

          min_posts: Minimum post count for profile results.

          min_quotes: Minimum quote count threshold (tweet_search_extractor)

          min_replies: Tweet or Community search minimum replies.

          min_retweets: Tweet or Community search minimum reposts.

          min_views: Tweet or Community search minimum views.

          native_retweets: Tweet or Community search native reposts.

          near: Restrict Tweet search to this place name.

          news: X search no longer supports filter:news. An extraction with news true answers
              424 `search_unavailable` & charges nothing.

          overlap_mode: Shortcut for dedupeMode=merge.

          place: Search within a place ID (tweet_search_extractor)

          place_country: Search within a country code (tweet_search_extractor)

          point_radius: Geo point radius, e.g. -73.99 40.73 25mi (tweet_search_extractor)

          query_type: Use Top for engagement. The relevance alias maps to Top.

          quotes: Choose whether tweet search includes, excludes, or isolates quotes.

          quotes_of_tweet_id: Only quotes of this tweet ID (tweet_search_extractor)

          relation_targets: Profile relations processed within one job. Protected profiles are skipped & the
              job ends with partial_failure.

          replies: Choose whether tweet search includes, excludes, or isolates replies.

          results_limit: Maximum unique results to emit. Billing follows emitted results, not this upper
              bound.

          retweets: Choose whether tweet search includes, excludes, or isolates reposts.

          retweets_of_tweet_id: Only retweets of this tweet ID (tweet_search_extractor)

          safe: Apply safe-search filtering to Tweet results.

          scope: Reply depth scope.

          search_queries: Search queries processed as one collection job. Each follows the rules of
              searchQuery, its structured fields & 512-character limit included.

          search_query: Required for tweet_search_extractor, people_search & community_search.
              tweet_search_extractor adds the structured search fields, such as fromUser &
              minFaves, to this query. X searches up to 512 characters. A longer tweet or
              people search answers 400, counted with the added fields.

          since_date: Tweet or Community search start date.

          since_id: Require Tweet IDs above this ID.

          since_time: Reply start time as ISO 8601 or Unix seconds.

          sort: Reply result order.

          source: X search no longer supports source. An extraction with it answers 424
              `search_unavailable` & charges nothing.

          start_cursor: Resume one reply target from this cursor.

          target_community_id: Required for community_post_extractor & community_search.

          target_community_ids: Community IDs processed as one collection job.

          target_list_id: Required for list_follower_explorer, list_member_extractor &
              list_post_extractor.

          target_list_ids: List IDs processed as one collection job.

          targets: Mixed targets auto-routed within one job. Use tweet, replies, quotes, thread, or
              profile_media kinds to collect attached media. Protected profiles are skipped &
              the job ends with partial_failure.

          target_space_id: Required for space_explorer. X names a Space's hosts & speakers without counts
              or bio, so Xquik reads each one's profile. Rows carry it, & profile filters such
              as minFollowers check it.

          target_tweet_ids: Tweet IDs processed as one collection job.

          target_usernames: Usernames processed concurrently in one job. With tweet_search_extractor, each
              username collects posts. Post & media jobs skip a protected profile & end with
              partial_failure.

          text_only_terms: Collects a post only when 1 of these words or quoted phrases is in its
              text, a link, its card or a quoted post. The author's name and username don't count.

          topic: Keep only the posts about this topic, such as "the Rust programming language". Each
              post the job reads is checked, only matching posts are stored, & each stored post
              costs 2 credits instead of its read price. A post the filter drops costs nothing.
              resultsLimit caps the posts read & checked. Works with tools that return posts. Send
              topic or imageShows, not both.

          to_user: Replies to this username (tweet_search_extractor).

          until_date: Tweet or Community search end date.

          until_time: Reply end time as ISO 8601 or Unix seconds.

          url: URL substring or domain filter (tweet_search_extractor)

          username_contains: Required username text.

          verified_only: Tweet or Community search verified authors.

          verified_type: Exact profile verification type.

          within: X search no longer supports within. An extraction with it answers 424
              `search_unavailable` & charges nothing. Use near alone.

          within_time: Restrict Tweets to this recent time window.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        extra_headers = {
            **strip_not_given({"Idempotency-Key": idempotency_key}),
            **(extra_headers or dict[str, str | Omit]()),
        }
        return cast(
            ExtractionRunResponse,
            await self._post(
                "/extractions",
                body=await async_maybe_transform(
                    {
                        "tool_type": tool_type,
                        "advanced_query": advanced_query,
                        "any_words": any_words,
                        "bio_contains": bio_contains,
                        "blue_verified_only": blue_verified_only,
                        "bounding_box": bounding_box,
                        "business_email_only": business_email_only,
                        "card_name": card_name,
                        "cashtags": cashtags,
                        "collection_strategy": collection_strategy,
                        "conversation_id": conversation_id,
                        "dedupe_across_targets": dedupe_across_targets,
                        "dedupe_mode": dedupe_mode,
                        "email_domains": email_domains,
                        "enrich_profiles": enrich_profiles,
                        "exact_phrase": exact_phrase,
                        "exclude_original_author": exclude_original_author,
                        "exclude_source": exclude_source,
                        "exclude_words": exclude_words,
                        "from_user": from_user,
                        "geocode": geocode,
                        "has_email": has_email,
                        "hashtags": hashtags,
                        "has_location": has_location,
                        "has_media_only": has_media_only,
                        "has_website": has_website,
                        "image_shows": image_shows,
                        "include_original_post": include_original_post,
                        "include_search_terms": include_search_terms,
                        "include_target_metadata": include_target_metadata,
                        "in_reply_to_tweet_id": in_reply_to_tweet_id,
                        "language": language,
                        "list_id": list_id,
                        "location_contains": location_contains,
                        "max_depth": max_depth,
                        "max_followers": max_followers,
                        "max_following": max_following,
                        "max_id": max_id,
                        "max_items_per_target": max_items_per_target,
                        "max_likes": max_likes,
                        "max_pages_per_target": max_pages_per_target,
                        "max_posts": max_posts,
                        "max_quotes": max_quotes,
                        "max_replies": max_replies,
                        "max_retweets": max_retweets,
                        "media_type": media_type,
                        "mentioning": mentioning,
                        "min_account_age_days": min_account_age_days,
                        "min_bookmarks": min_bookmarks,
                        "min_faves": min_faves,
                        "min_followers": min_followers,
                        "min_following": min_following,
                        "min_posts": min_posts,
                        "min_quotes": min_quotes,
                        "min_replies": min_replies,
                        "min_retweets": min_retweets,
                        "min_views": min_views,
                        "native_retweets": native_retweets,
                        "near": near,
                        "news": news,
                        "overlap_mode": overlap_mode,
                        "place": place,
                        "place_country": place_country,
                        "point_radius": point_radius,
                        "query_type": query_type,
                        "quotes": quotes,
                        "quotes_of_tweet_id": quotes_of_tweet_id,
                        "relation_targets": relation_targets,
                        "replies": replies,
                        "results_limit": results_limit,
                        "retweets": retweets,
                        "retweets_of_tweet_id": retweets_of_tweet_id,
                        "safe": safe,
                        "scope": scope,
                        "search_queries": search_queries,
                        "search_query": search_query,
                        "since_date": since_date,
                        "since_id": since_id,
                        "since_time": since_time,
                        "sort": sort,
                        "source": source,
                        "start_cursor": start_cursor,
                        "target_community_id": target_community_id,
                        "target_community_ids": target_community_ids,
                        "target_list_id": target_list_id,
                        "target_list_ids": target_list_ids,
                        "targets": targets,
                        "target_space_id": target_space_id,
                        "target_tweet_id": target_tweet_id,
                        "target_tweet_ids": target_tweet_ids,
                        "target_username": target_username,
                        "target_usernames": target_usernames,
                        "text_only_terms": text_only_terms,
                        "topic": topic,
                        "to_user": to_user,
                        "until_date": until_date,
                        "until_time": until_time,
                        "url": url,
                        "username_contains": username_contains,
                        "verified_only": verified_only,
                        "verified_type": verified_type,
                        "within": within,
                        "within_time": within_time,
                    },
                    extraction_run_params.ExtractionRunParams,
                ),
                options=make_request_options(
                    extra_headers=extra_headers,
                    extra_query=extra_query,
                    extra_body=extra_body,
                    timeout=timeout,
                    query=await async_maybe_transform({"dry_run": dry_run}, extraction_run_params.ExtractionRunParams),
                ),
                cast_to=cast(Any, ExtractionRunResponse),
            ),
        )


class ExtractionsResourceWithRawResponse:
    def __init__(self, extractions: ExtractionsResource) -> None:
        self._extractions = extractions

        self.retrieve = to_raw_response_wrapper(
            extractions.retrieve,
        )
        self.list = to_raw_response_wrapper(
            extractions.list,
        )
        self.cancel = to_raw_response_wrapper(
            extractions.cancel,
        )
        self.estimate_cost = to_raw_response_wrapper(
            extractions.estimate_cost,
        )
        self.export_results = to_custom_raw_response_wrapper(
            extractions.export_results,
            BinaryAPIResponse,
        )
        self.run = to_raw_response_wrapper(
            extractions.run,
        )


class AsyncExtractionsResourceWithRawResponse:
    def __init__(self, extractions: AsyncExtractionsResource) -> None:
        self._extractions = extractions

        self.retrieve = async_to_raw_response_wrapper(
            extractions.retrieve,
        )
        self.list = async_to_raw_response_wrapper(
            extractions.list,
        )
        self.cancel = async_to_raw_response_wrapper(
            extractions.cancel,
        )
        self.estimate_cost = async_to_raw_response_wrapper(
            extractions.estimate_cost,
        )
        self.export_results = async_to_custom_raw_response_wrapper(
            extractions.export_results,
            AsyncBinaryAPIResponse,
        )
        self.run = async_to_raw_response_wrapper(
            extractions.run,
        )


class ExtractionsResourceWithStreamingResponse:
    def __init__(self, extractions: ExtractionsResource) -> None:
        self._extractions = extractions

        self.retrieve = to_streamed_response_wrapper(
            extractions.retrieve,
        )
        self.list = to_streamed_response_wrapper(
            extractions.list,
        )
        self.cancel = to_streamed_response_wrapper(
            extractions.cancel,
        )
        self.estimate_cost = to_streamed_response_wrapper(
            extractions.estimate_cost,
        )
        self.export_results = to_custom_streamed_response_wrapper(
            extractions.export_results,
            StreamedBinaryAPIResponse,
        )
        self.run = to_streamed_response_wrapper(
            extractions.run,
        )


class AsyncExtractionsResourceWithStreamingResponse:
    def __init__(self, extractions: AsyncExtractionsResource) -> None:
        self._extractions = extractions

        self.retrieve = async_to_streamed_response_wrapper(
            extractions.retrieve,
        )
        self.list = async_to_streamed_response_wrapper(
            extractions.list,
        )
        self.cancel = async_to_streamed_response_wrapper(
            extractions.cancel,
        )
        self.estimate_cost = async_to_streamed_response_wrapper(
            extractions.estimate_cost,
        )
        self.export_results = async_to_custom_streamed_response_wrapper(
            extractions.export_results,
            AsyncStreamedBinaryAPIResponse,
        )
        self.run = async_to_streamed_response_wrapper(
            extractions.run,
        )
