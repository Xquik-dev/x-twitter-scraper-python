# SPDX-FileCopyrightText: 2026 Xquik contributors
#
# SPDX-License-Identifier: Apache-2.0

from __future__ import annotations

from typing import Any, cast

import httpx

from ..._types import Body, Omit, Query, Headers, NotGiven, SequenceNotStr, omit, not_given
from ..._utils import path_template, maybe_transform, async_maybe_transform
from ..._compat import cached_property
from ...types.x import account_list_params, account_create_params, account_reauth_params, account_bulk_retry_params
from ..._resource import SyncAPIResource, AsyncAPIResource
from ..._response import (
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
)
from ..._base_client import make_request_options
from ...types.x.x_account_detail import XAccountDetail
from ...types.x.account_list_response import AccountListResponse
from ...types.x.account_create_response import AccountCreateResponse
from ...types.x.account_delete_response import AccountDeleteResponse
from ...types.x.account_reauth_response import AccountReauthResponse
from ...types.x.account_bulk_retry_response import AccountBulkRetryResponse

__all__ = ["AccountsResource", "AsyncAccountsResource"]


class AccountsResource(SyncAPIResource):
    """Connected X account management"""

    @cached_property
    def with_raw_response(self) -> AccountsResourceWithRawResponse:
        """
        Prefix for any HTTP method call that returns the raw response object instead of the parsed content.

        For more information, see https://www.github.com/Xquik-dev/x-twitter-scraper-python#accessing-raw-response-data
        """
        return AccountsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AccountsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/Xquik-dev/x-twitter-scraper-python#with_streaming_response
        """
        return AccountsResourceWithStreamingResponse(self)

    def create(
        self,
        *,
        email: str,
        password: str,
        totp_secret: str,
        username: str,
        connection_attempt_id: str | Omit = omit,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AccountCreateResponse:
        """
        Starts a secure X account connection flow.

        Args:
          email: Account email

          password: Account password

          totp_secret: Authenticator App TOTP secret required for durable login

          username: X username of the account to connect, with or without @

          connection_attempt_id: An ID you generate to read this attempt's status, even if the response never
              reaches you. Leave it out to get one in a pending response.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return cast(
            AccountCreateResponse,
            self._post(
                "/x/accounts",
                body=maybe_transform(
                    {
                        "email": email,
                        "password": password,
                        "totp_secret": totp_secret,
                        "username": username,
                        "connection_attempt_id": connection_attempt_id,
                    },
                    account_create_params.AccountCreateParams,
                ),
                options=make_request_options(
                    extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
                ),
                cast_to=cast(Any, AccountCreateResponse),
            ),
        )

    def retrieve(
        self,
        id: str,
        *,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> XAccountDetail:
        """
        Returns one connected X account and its current status.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return self._get(
            path_template("/x/accounts/{id}", id=id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=XAccountDetail,
        )

    def list(
        self,
        *,
        cursor: str | Omit = omit,
        limit: int | Omit = omit,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AccountListResponse:
        """Returns connected accounts in creation order.

        Omit pagination for up to 10,000
        accounts. Send limit or cursor for legacy pagination.

        Args:
          cursor: Previous nextCursor. The after alias also works. Offset pagination is not
              supported.

          limit: Maximum items per page: 1 to 100, default 50. Credits can reduce paid results.
              With none affordable, it returns 402 insufficient_credits.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get(
            "/x/accounts",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "cursor": cursor,
                        "limit": limit,
                    },
                    account_list_params.AccountListParams,
                ),
            ),
            cast_to=AccountListResponse,
        )

    def delete(
        self,
        id: str,
        *,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AccountDeleteResponse:
        """
        Disconnects one X account and removes stored session access.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return self._delete(
            path_template("/x/accounts/{id}", id=id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=AccountDeleteResponse,
        )

    def bulk_retry(
        self,
        *,
        account_ids: SequenceNotStr[str] | Omit = omit,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AccountBulkRetryResponse:
        """
        Clears loginFailedAt and loginFailureReason for every account with a transient
        or automated failure reason. Each can then retry on its next use. Name accounts
        in accountIds to retry only those. Needs a dashboard session, since each retry
        signs in to X again.

        Args:
          account_ids: IDs of the X accounts to retry. Accounts that failed for another reason, or
              belong to someone else, stay as they are.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._post(
            "/x/accounts/bulk-retry",
            body=maybe_transform(
                {"account_ids": account_ids},
                account_bulk_retry_params.AccountBulkRetryParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=AccountBulkRetryResponse,
        )

    def reauth(
        self,
        id: str,
        *,
        password: str,
        connection_attempt_id: str | Omit = omit,
        email: str | Omit = omit,
        manual_unlock_confirmed: bool | Omit = omit,
        totp_secret: str | Omit = omit,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AccountReauthResponse:
        """
        Starts re-authentication for an existing X account connection.

        Args:
          password: Updated account password

          connection_attempt_id: An ID you generate to read this reconnect's status, even if the response never
              reaches you. Leave it out to get one in a pending response.

          email: Email for the X account (updates stored email)

          manual_unlock_confirmed: Set to true on API-key calls after settling a 429 with reason locked or challenge on
              x.com. Xquik does not store this flag, so send true on every retry, including after waiting.
              For locked, you can reconnect as soon as X unlocks the account, and a 1-hour rest starts only
              from the 3rd lock within an hour. For challenge, cooldowns last at least 1 hour, or longer
              after repeated failures. Send true first, and wait only if that call returns 429 with
              retryAfterMs. The default is false, and this field has no effect on suspended accounts.

          totp_secret: Replacement Authenticator App TOTP secret. Omit it to reuse the saved secret.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return cast(
            AccountReauthResponse,
            self._post(
                path_template("/x/accounts/{id}/reauth", id=id),
                body=maybe_transform(
                    {
                        "password": password,
                        "connection_attempt_id": connection_attempt_id,
                        "email": email,
                        "manual_unlock_confirmed": manual_unlock_confirmed,
                        "totp_secret": totp_secret,
                    },
                    account_reauth_params.AccountReauthParams,
                ),
                options=make_request_options(
                    extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
                ),
                cast_to=cast(Any, AccountReauthResponse),
            ),
        )


class AsyncAccountsResource(AsyncAPIResource):
    """Connected X account management"""

    @cached_property
    def with_raw_response(self) -> AsyncAccountsResourceWithRawResponse:
        """
        Prefix for any HTTP method call that returns the raw response object instead of the parsed content.

        For more information, see https://www.github.com/Xquik-dev/x-twitter-scraper-python#accessing-raw-response-data
        """
        return AsyncAccountsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncAccountsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/Xquik-dev/x-twitter-scraper-python#with_streaming_response
        """
        return AsyncAccountsResourceWithStreamingResponse(self)

    async def create(
        self,
        *,
        email: str,
        password: str,
        totp_secret: str,
        username: str,
        connection_attempt_id: str | Omit = omit,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AccountCreateResponse:
        """
        Starts a secure X account connection flow.

        Args:
          email: Account email

          password: Account password

          totp_secret: Authenticator App TOTP secret required for durable login

          username: X username of the account to connect, with or without @

          connection_attempt_id: An ID you generate to read this attempt's status, even if the response never
              reaches you. Leave it out to get one in a pending response.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return cast(
            AccountCreateResponse,
            await self._post(
                "/x/accounts",
                body=await async_maybe_transform(
                    {
                        "email": email,
                        "password": password,
                        "totp_secret": totp_secret,
                        "username": username,
                        "connection_attempt_id": connection_attempt_id,
                    },
                    account_create_params.AccountCreateParams,
                ),
                options=make_request_options(
                    extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
                ),
                cast_to=cast(Any, AccountCreateResponse),
            ),
        )

    async def retrieve(
        self,
        id: str,
        *,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> XAccountDetail:
        """
        Returns one connected X account and its current status.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return await self._get(
            path_template("/x/accounts/{id}", id=id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=XAccountDetail,
        )

    async def list(
        self,
        *,
        cursor: str | Omit = omit,
        limit: int | Omit = omit,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AccountListResponse:
        """Returns connected accounts in creation order.

        Omit pagination for up to 10,000
        accounts. Send limit or cursor for legacy pagination.

        Args:
          cursor: Previous nextCursor. The after alias also works. Offset pagination is not
              supported.

          limit: Maximum items per page: 1 to 100, default 50. Credits can reduce paid results.
              With none affordable, it returns 402 insufficient_credits.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._get(
            "/x/accounts",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {
                        "cursor": cursor,
                        "limit": limit,
                    },
                    account_list_params.AccountListParams,
                ),
            ),
            cast_to=AccountListResponse,
        )

    async def delete(
        self,
        id: str,
        *,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AccountDeleteResponse:
        """
        Disconnects one X account and removes stored session access.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return await self._delete(
            path_template("/x/accounts/{id}", id=id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=AccountDeleteResponse,
        )

    async def bulk_retry(
        self,
        *,
        account_ids: SequenceNotStr[str] | Omit = omit,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AccountBulkRetryResponse:
        """
        Clears loginFailedAt and loginFailureReason for every account with a transient
        or automated failure reason. Each can then retry on its next use. Name accounts
        in accountIds to retry only those. Needs a dashboard session, since each retry
        signs in to X again.

        Args:
          account_ids: IDs of the X accounts to retry. Accounts that failed for another reason, or
              belong to someone else, stay as they are.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._post(
            "/x/accounts/bulk-retry",
            body=await async_maybe_transform(
                {"account_ids": account_ids},
                account_bulk_retry_params.AccountBulkRetryParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=AccountBulkRetryResponse,
        )

    async def reauth(
        self,
        id: str,
        *,
        password: str,
        connection_attempt_id: str | Omit = omit,
        email: str | Omit = omit,
        manual_unlock_confirmed: bool | Omit = omit,
        totp_secret: str | Omit = omit,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AccountReauthResponse:
        """
        Starts re-authentication for an existing X account connection.

        Args:
          password: Updated account password

          connection_attempt_id: An ID you generate to read this reconnect's status, even if the response never
              reaches you. Leave it out to get one in a pending response.

          email: Email for the X account (updates stored email)

          manual_unlock_confirmed: Set to true on API-key calls after settling a 429 with reason locked or challenge on
              x.com. Xquik does not store this flag, so send true on every retry, including after waiting.
              For locked, you can reconnect as soon as X unlocks the account, and a 1-hour rest starts only
              from the 3rd lock within an hour. For challenge, cooldowns last at least 1 hour, or longer
              after repeated failures. Send true first, and wait only if that call returns 429 with
              retryAfterMs. The default is false, and this field has no effect on suspended accounts.

          totp_secret: Replacement Authenticator App TOTP secret. Omit it to reuse the saved secret.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return cast(
            AccountReauthResponse,
            await self._post(
                path_template("/x/accounts/{id}/reauth", id=id),
                body=await async_maybe_transform(
                    {
                        "password": password,
                        "connection_attempt_id": connection_attempt_id,
                        "email": email,
                        "manual_unlock_confirmed": manual_unlock_confirmed,
                        "totp_secret": totp_secret,
                    },
                    account_reauth_params.AccountReauthParams,
                ),
                options=make_request_options(
                    extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
                ),
                cast_to=cast(Any, AccountReauthResponse),
            ),
        )


class AccountsResourceWithRawResponse:
    def __init__(self, accounts: AccountsResource) -> None:
        self._accounts = accounts

        self.create = to_raw_response_wrapper(
            accounts.create,
        )
        self.retrieve = to_raw_response_wrapper(
            accounts.retrieve,
        )
        self.list = to_raw_response_wrapper(
            accounts.list,
        )
        self.delete = to_raw_response_wrapper(
            accounts.delete,
        )
        self.bulk_retry = to_raw_response_wrapper(
            accounts.bulk_retry,
        )
        self.reauth = to_raw_response_wrapper(
            accounts.reauth,
        )


class AsyncAccountsResourceWithRawResponse:
    def __init__(self, accounts: AsyncAccountsResource) -> None:
        self._accounts = accounts

        self.create = async_to_raw_response_wrapper(
            accounts.create,
        )
        self.retrieve = async_to_raw_response_wrapper(
            accounts.retrieve,
        )
        self.list = async_to_raw_response_wrapper(
            accounts.list,
        )
        self.delete = async_to_raw_response_wrapper(
            accounts.delete,
        )
        self.bulk_retry = async_to_raw_response_wrapper(
            accounts.bulk_retry,
        )
        self.reauth = async_to_raw_response_wrapper(
            accounts.reauth,
        )


class AccountsResourceWithStreamingResponse:
    def __init__(self, accounts: AccountsResource) -> None:
        self._accounts = accounts

        self.create = to_streamed_response_wrapper(
            accounts.create,
        )
        self.retrieve = to_streamed_response_wrapper(
            accounts.retrieve,
        )
        self.list = to_streamed_response_wrapper(
            accounts.list,
        )
        self.delete = to_streamed_response_wrapper(
            accounts.delete,
        )
        self.bulk_retry = to_streamed_response_wrapper(
            accounts.bulk_retry,
        )
        self.reauth = to_streamed_response_wrapper(
            accounts.reauth,
        )


class AsyncAccountsResourceWithStreamingResponse:
    def __init__(self, accounts: AsyncAccountsResource) -> None:
        self._accounts = accounts

        self.create = async_to_streamed_response_wrapper(
            accounts.create,
        )
        self.retrieve = async_to_streamed_response_wrapper(
            accounts.retrieve,
        )
        self.list = async_to_streamed_response_wrapper(
            accounts.list,
        )
        self.delete = async_to_streamed_response_wrapper(
            accounts.delete,
        )
        self.bulk_retry = async_to_streamed_response_wrapper(
            accounts.bulk_retry,
        )
        self.reauth = async_to_streamed_response_wrapper(
            accounts.reauth,
        )
