from __future__ import annotations

from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RawError,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_empty_response,
    empty_response,
    form_body,
    param,
    raw_error_response,
    unwrap,
)
from ..errors.describe_stack_refactor_error import DescribeStackRefactorErrorBody, describe_stack_refactor_error_mapper
from ..models.action_create_stack_refactor_request import (
    ActionCreateStackRefactorRequest,
    ActionCreateStackRefactorRequestDict,
)
from ..models.action_describe_stack_refactor_request import (
    ActionDescribeStackRefactorRequest,
    ActionDescribeStackRefactorRequestDict,
)
from ..models.action_execute_stack_refactor_request import (
    ActionExecuteStackRefactorRequest,
    ActionExecuteStackRefactorRequestDict,
)
from ..models.action_list_stack_refactors_request import (
    ActionListStackRefactorsRequest,
    ActionListStackRefactorsRequestDict,
)
from ..server.server import Server


class StackRefactor:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = StackRefactorWithRawResponse(client, server, auth)

    def create_stack_refactor(
        self,
        body: ActionCreateStackRefactorRequest | ActionCreateStackRefactorRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a refactor across multiple stacks, with the list of stacks and resources that are affected.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_stack_refactor(body, request_options=request_options))

    def describe_stack_refactor(
        self,
        body: ActionDescribeStackRefactorRequest | ActionDescribeStackRefactorRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the stack refactor status.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: StackRefactorNotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_stack_refactor(body, request_options=request_options))

    def execute_stack_refactor(
        self,
        body: ActionExecuteStackRefactorRequest | ActionExecuteStackRefactorRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Executes the stack refactor operation.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.execute_stack_refactor(body, request_options=request_options))

    def list_stack_refactors(
        self,
        body: ActionListStackRefactorsRequest | ActionListStackRefactorsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Lists all account stack refactor operations and their statuses.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_stack_refactors(body, request_options=request_options))

    @property
    def with_raw_response(self) -> StackRefactorWithRawResponse:
        return self._with_raw_response


class AsyncStackRefactor:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncStackRefactorWithRawResponse(client, server, auth)

    async def create_stack_refactor(
        self,
        body: ActionCreateStackRefactorRequest | ActionCreateStackRefactorRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a refactor across multiple stacks, with the list of stacks and resources that are affected.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_stack_refactor(body, request_options=request_options))

    async def describe_stack_refactor(
        self,
        body: ActionDescribeStackRefactorRequest | ActionDescribeStackRefactorRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the stack refactor status.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: StackRefactorNotFoundException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_stack_refactor(body, request_options=request_options))

    async def execute_stack_refactor(
        self,
        body: ActionExecuteStackRefactorRequest | ActionExecuteStackRefactorRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Executes the stack refactor operation.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.execute_stack_refactor(body, request_options=request_options))

    async def list_stack_refactors(
        self,
        body: ActionListStackRefactorsRequest | ActionListStackRefactorsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists all account stack refactor operations and their statuses.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.list_stack_refactors(body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncStackRefactorWithRawResponse:
        return self._with_raw_response


class StackRefactorWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_stack_refactor(
        self,
        body: ActionCreateStackRefactorRequest | ActionCreateStackRefactorRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Creates a refactor across multiple stacks, with the list of stacks and resources that are affected.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateStackRefactor"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionCreateStackRefactorRequest | ActionCreateStackRefactorRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def describe_stack_refactor(
        self,
        body: ActionDescribeStackRefactorRequest | ActionDescribeStackRefactorRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeStackRefactorErrorBody]:
        """Describes the stack refactor status.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeStackRefactor"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeStackRefactorRequest | ActionDescribeStackRefactorRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_stack_refactor_error_mapper,
            request_options=request_options,
        )

    def execute_stack_refactor(
        self,
        body: ActionExecuteStackRefactorRequest | ActionExecuteStackRefactorRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Executes the stack refactor operation.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ExecuteStackRefactor"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionExecuteStackRefactorRequest | ActionExecuteStackRefactorRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def list_stack_refactors(
        self,
        body: ActionListStackRefactorsRequest | ActionListStackRefactorsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Lists all account stack refactor operations and their statuses.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ListStackRefactors"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionListStackRefactorsRequest | ActionListStackRefactorsRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncStackRefactorWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_stack_refactor(
        self,
        body: ActionCreateStackRefactorRequest | ActionCreateStackRefactorRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Creates a refactor across multiple stacks, with the list of stacks and resources that are affected.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateStackRefactor"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionCreateStackRefactorRequest | ActionCreateStackRefactorRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def describe_stack_refactor(
        self,
        body: ActionDescribeStackRefactorRequest | ActionDescribeStackRefactorRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeStackRefactorErrorBody]:
        """Describes the stack refactor status.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeStackRefactor"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeStackRefactorRequest | ActionDescribeStackRefactorRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_stack_refactor_error_mapper,
            request_options=request_options,
        )

    async def execute_stack_refactor(
        self,
        body: ActionExecuteStackRefactorRequest | ActionExecuteStackRefactorRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Executes the stack refactor operation.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ExecuteStackRefactor"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionExecuteStackRefactorRequest | ActionExecuteStackRefactorRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def list_stack_refactors(
        self,
        body: ActionListStackRefactorsRequest | ActionListStackRefactorsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Lists all account stack refactor operations and their statuses.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ListStackRefactors"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionListStackRefactorsRequest | ActionListStackRefactorsRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )
