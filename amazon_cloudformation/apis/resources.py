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
from ..models.action_describe_stack_resources_request import (
    ActionDescribeStackResourcesRequest,
    ActionDescribeStackResourcesRequestDict,
)
from ..models.action_list_stack_resources_request import (
    ActionListStackResourcesRequest,
    ActionListStackResourcesRequestDict,
)
from ..server.server import Server


class Resources:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ResourcesWithRawResponse(client, server, auth)

    def describe_stack_resources(
        self,
        body: ActionDescribeStackResourcesRequest | ActionDescribeStackResourcesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns Amazon Web Services resource descriptions for running and deleted stacks. If StackName is specified,
        all the associated resources that are part of the stack are returned. If PhysicalResourceId is specified, the
        associated resources of the stack that the resource belongs to are returned. Only the first 100 resources will
        be returned. If your stack has more resources than this, you should use ListStackResources instead. For deleted
        stacks, DescribeStackResources returns resource information for up to 90 days after the stack has been deleted.
        You must specify either StackName or PhysicalResourceId, but not both. In addition, you can specify
        LogicalResourceId to filter the returned result. For more information about resources, the LogicalResourceId and
        PhysicalResourceId, see the CloudFormation User Guide. A ValidationError is returned if you specify both
        StackName and PhysicalResourceId in the same request.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_stack_resources(body, request_options=request_options))

    def list_stack_resources(
        self,
        body: ActionListStackResourcesRequest | ActionListStackResourcesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns descriptions of all resources of the specified stack. For deleted stacks, ListStackResources returns
        resource information for up to 90 days after the stack has been deleted.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_stack_resources(body, request_options=request_options))

    @property
    def with_raw_response(self) -> ResourcesWithRawResponse:
        return self._with_raw_response


class AsyncResources:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncResourcesWithRawResponse(client, server, auth)

    async def describe_stack_resources(
        self,
        body: ActionDescribeStackResourcesRequest | ActionDescribeStackResourcesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns Amazon Web Services resource descriptions for running and deleted stacks. If StackName is specified,
        all the associated resources that are part of the stack are returned. If PhysicalResourceId is specified, the
        associated resources of the stack that the resource belongs to are returned. Only the first 100 resources will
        be returned. If your stack has more resources than this, you should use ListStackResources instead. For deleted
        stacks, DescribeStackResources returns resource information for up to 90 days after the stack has been deleted.
        You must specify either StackName or PhysicalResourceId, but not both. In addition, you can specify
        LogicalResourceId to filter the returned result. For more information about resources, the LogicalResourceId and
        PhysicalResourceId, see the CloudFormation User Guide. A ValidationError is returned if you specify both
        StackName and PhysicalResourceId in the same request.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_stack_resources(body, request_options=request_options))

    async def list_stack_resources(
        self,
        body: ActionListStackResourcesRequest | ActionListStackResourcesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns descriptions of all resources of the specified stack. For deleted stacks, ListStackResources returns
        resource information for up to 90 days after the stack has been deleted.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.list_stack_resources(body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncResourcesWithRawResponse:
        return self._with_raw_response


class ResourcesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def describe_stack_resources(
        self,
        body: ActionDescribeStackResourcesRequest | ActionDescribeStackResourcesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Returns Amazon Web Services resource descriptions for running and deleted stacks. If StackName is specified,
        all the associated resources that are part of the stack are returned. If PhysicalResourceId is specified, the
        associated resources of the stack that the resource belongs to are returned. Only the first 100 resources will
        be returned. If your stack has more resources than this, you should use ListStackResources instead. For deleted
        stacks, DescribeStackResources returns resource information for up to 90 days after the stack has been deleted.
        You must specify either StackName or PhysicalResourceId, but not both. In addition, you can specify
        LogicalResourceId to filter the returned result. For more information about resources, the LogicalResourceId and
        PhysicalResourceId, see the CloudFormation User Guide. A ValidationError is returned if you specify both
        StackName and PhysicalResourceId in the same request.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeStackResources"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeStackResourcesRequest | ActionDescribeStackResourcesRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def list_stack_resources(
        self,
        body: ActionListStackResourcesRequest | ActionListStackResourcesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Returns descriptions of all resources of the specified stack. For deleted stacks, ListStackResources returns
        resource information for up to 90 days after the stack has been deleted.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ListStackResources"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionListStackResourcesRequest | ActionListStackResourcesRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncResourcesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def describe_stack_resources(
        self,
        body: ActionDescribeStackResourcesRequest | ActionDescribeStackResourcesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Returns Amazon Web Services resource descriptions for running and deleted stacks. If StackName is specified,
        all the associated resources that are part of the stack are returned. If PhysicalResourceId is specified, the
        associated resources of the stack that the resource belongs to are returned. Only the first 100 resources will
        be returned. If your stack has more resources than this, you should use ListStackResources instead. For deleted
        stacks, DescribeStackResources returns resource information for up to 90 days after the stack has been deleted.
        You must specify either StackName or PhysicalResourceId, but not both. In addition, you can specify
        LogicalResourceId to filter the returned result. For more information about resources, the LogicalResourceId and
        PhysicalResourceId, see the CloudFormation User Guide. A ValidationError is returned if you specify both
        StackName and PhysicalResourceId in the same request.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeStackResources"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeStackResourcesRequest | ActionDescribeStackResourcesRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def list_stack_resources(
        self,
        body: ActionListStackResourcesRequest | ActionListStackResourcesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Returns descriptions of all resources of the specified stack. For deleted stacks, ListStackResources returns
        resource information for up to 90 days after the stack has been deleted.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ListStackResources"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionListStackResourcesRequest | ActionListStackResourcesRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )
