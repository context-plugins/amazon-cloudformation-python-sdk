from __future__ import annotations

from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_empty_response,
    empty_response,
    form_body,
    param,
    unwrap,
)
from ..errors.describe_stack_set_operation_error import (
    DescribeStackSetOperationErrorBody,
    describe_stack_set_operation_error_mapper,
)
from ..errors.list_stack_set_operations_error import (
    ListStackSetOperationsErrorBody,
    list_stack_set_operations_error_mapper,
)
from ..errors.stop_stack_set_operation_error import (
    StopStackSetOperationErrorBody,
    stop_stack_set_operation_error_mapper,
)
from ..models.action_describe_stack_set_operation_request import (
    ActionDescribeStackSetOperationRequest,
    ActionDescribeStackSetOperationRequestDict,
)
from ..models.action_list_stack_set_operations_request import (
    ActionListStackSetOperationsRequest,
    ActionListStackSetOperationsRequestDict,
)
from ..models.action_stop_stack_set_operation_request import (
    ActionStopStackSetOperationRequest,
    ActionStopStackSetOperationRequestDict,
)
from ..server.server import Server


class StackSetOperationApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = StackSetOperationApiWithRawResponse(client, server, auth)

    def describe_stack_set_operation(
        self,
        body: ActionDescribeStackSetOperationRequest | ActionDescribeStackSetOperationRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the description of the specified StackSet operation. This API provides strongly consistent reads
        meaning it will always return the most up-to-date data.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: OperationNotFoundException; StackSetNotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_stack_set_operation(body, request_options=request_options))

    def list_stack_set_operations(
        self,
        body: ActionListStackSetOperationsRequest | ActionListStackSetOperationsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns summary information about operations performed on a StackSet. This API provides eventually consistent
        reads meaning it may take some time but will eventually return the most up-to-date data.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: StackSetNotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_stack_set_operations(body, request_options=request_options))

    def stop_stack_set_operation(
        self,
        body: ActionStopStackSetOperationRequest | ActionStopStackSetOperationRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Stops an in-progress operation on a StackSet and its associated stack instances. StackSets will cancel all
        the unstarted stack instance deployments and wait for those are in-progress to complete.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidOperationException OperationNotFoundException; StackSetNotFoundException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.stop_stack_set_operation(body, request_options=request_options))

    @property
    def with_raw_response(self) -> StackSetOperationApiWithRawResponse:
        return self._with_raw_response


class AsyncStackSetOperationApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncStackSetOperationApiWithRawResponse(client, server, auth)

    async def describe_stack_set_operation(
        self,
        body: ActionDescribeStackSetOperationRequest | ActionDescribeStackSetOperationRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the description of the specified StackSet operation. This API provides strongly consistent reads
        meaning it will always return the most up-to-date data.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: OperationNotFoundException; StackSetNotFoundException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_stack_set_operation(body, request_options=request_options))

    async def list_stack_set_operations(
        self,
        body: ActionListStackSetOperationsRequest | ActionListStackSetOperationsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns summary information about operations performed on a StackSet. This API provides eventually consistent
        reads meaning it may take some time but will eventually return the most up-to-date data.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: StackSetNotFoundException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.list_stack_set_operations(body, request_options=request_options))

    async def stop_stack_set_operation(
        self,
        body: ActionStopStackSetOperationRequest | ActionStopStackSetOperationRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Stops an in-progress operation on a StackSet and its associated stack instances. StackSets will cancel all
        the unstarted stack instance deployments and wait for those are in-progress to complete.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidOperationException OperationNotFoundException; StackSetNotFoundException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.stop_stack_set_operation(body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncStackSetOperationApiWithRawResponse:
        return self._with_raw_response


class StackSetOperationApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def describe_stack_set_operation(
        self,
        body: ActionDescribeStackSetOperationRequest | ActionDescribeStackSetOperationRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeStackSetOperationErrorBody]:
        """Returns the description of the specified StackSet operation. This API provides strongly consistent reads
        meaning it will always return the most up-to-date data.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeStackSetOperation"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeStackSetOperationRequest | ActionDescribeStackSetOperationRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_stack_set_operation_error_mapper,
            request_options=request_options,
        )

    def list_stack_set_operations(
        self,
        body: ActionListStackSetOperationsRequest | ActionListStackSetOperationsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListStackSetOperationsErrorBody]:
        """Returns summary information about operations performed on a StackSet. This API provides eventually consistent
        reads meaning it may take some time but will eventually return the most up-to-date data.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ListStackSetOperations"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionListStackSetOperationsRequest | ActionListStackSetOperationsRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_stack_set_operations_error_mapper,
            request_options=request_options,
        )

    def stop_stack_set_operation(
        self,
        body: ActionStopStackSetOperationRequest | ActionStopStackSetOperationRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, StopStackSetOperationErrorBody]:
        """Stops an in-progress operation on a StackSet and its associated stack instances. StackSets will cancel all
        the unstarted stack instance deployments and wait for those are in-progress to complete.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=StopStackSetOperation"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionStopStackSetOperationRequest | ActionStopStackSetOperationRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=stop_stack_set_operation_error_mapper,
            request_options=request_options,
        )


class AsyncStackSetOperationApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def describe_stack_set_operation(
        self,
        body: ActionDescribeStackSetOperationRequest | ActionDescribeStackSetOperationRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeStackSetOperationErrorBody]:
        """Returns the description of the specified StackSet operation. This API provides strongly consistent reads
        meaning it will always return the most up-to-date data.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeStackSetOperation"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeStackSetOperationRequest | ActionDescribeStackSetOperationRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_stack_set_operation_error_mapper,
            request_options=request_options,
        )

    async def list_stack_set_operations(
        self,
        body: ActionListStackSetOperationsRequest | ActionListStackSetOperationsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListStackSetOperationsErrorBody]:
        """Returns summary information about operations performed on a StackSet. This API provides eventually consistent
        reads meaning it may take some time but will eventually return the most up-to-date data.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ListStackSetOperations"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionListStackSetOperationsRequest | ActionListStackSetOperationsRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_stack_set_operations_error_mapper,
            request_options=request_options,
        )

    async def stop_stack_set_operation(
        self,
        body: ActionStopStackSetOperationRequest | ActionStopStackSetOperationRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, StopStackSetOperationErrorBody]:
        """Stops an in-progress operation on a StackSet and its associated stack instances. StackSets will cancel all
        the unstarted stack instance deployments and wait for those are in-progress to complete.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=StopStackSetOperation"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionStopStackSetOperationRequest | ActionStopStackSetOperationRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=stop_stack_set_operation_error_mapper,
            request_options=request_options,
        )
