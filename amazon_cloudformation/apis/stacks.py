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
from ..errors.create_stack_error import CreateStackErrorBody, create_stack_error_mapper
from ..errors.delete_stack_error import DeleteStackErrorBody, delete_stack_error_mapper
from ..errors.import_stacks_to_stack_set_error import (
    ImportStacksToStackSetErrorBody,
    import_stacks_to_stack_set_error_mapper,
)
from ..errors.update_stack_error import UpdateStackErrorBody, update_stack_error_mapper
from ..models.action_create_stack_request import ActionCreateStackRequest, ActionCreateStackRequestDict
from ..models.action_delete_stack_request import ActionDeleteStackRequest, ActionDeleteStackRequestDict
from ..models.action_describe_stacks_request import ActionDescribeStacksRequest, ActionDescribeStacksRequestDict
from ..models.action_import_stacks_to_stack_set_request import (
    ActionImportStacksToStackSetRequest,
    ActionImportStacksToStackSetRequestDict,
)
from ..models.action_list_stacks_request import ActionListStacksRequest, ActionListStacksRequestDict
from ..models.action_update_stack_request import ActionUpdateStackRequest, ActionUpdateStackRequestDict
from ..server.server import Server


class Stacks:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = StacksWithRawResponse(client, server, auth)

    def create_stack(
        self,
        body: ActionCreateStackRequest | ActionCreateStackRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a stack as specified in the template. After the call completes successfully, the stack creation
        starts. You can check the status of the stack through the DescribeStacks operation. For more information about
        creating a stack and monitoring stack progress, see Managing Amazon Web Services resources as a single unit with
        CloudFormation stacks in the CloudFormation User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AlreadyExistsException; InsufficientCapabilitiesException; LimitExceededException;
                TokenAlreadyExistsException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_stack(body, request_options=request_options))

    def delete_stack(
        self,
        body: ActionDeleteStackRequest | ActionDeleteStackRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a specified stack. Once the call completes successfully, stack deletion starts. Deleted stacks don't
        show up in the DescribeStacks operation if the deletion has been completed successfully. For more information
        about deleting a stack, see Delete a stack from the CloudFormation console in the CloudFormation User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: TokenAlreadyExistsException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_stack(body, request_options=request_options))

    def describe_stacks(
        self,
        body: ActionDescribeStacksRequest | ActionDescribeStacksRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the description for the specified stack; if no stack name was specified, then it returns the
        description for all the stacks created. For more information about a stack's event history, see Understand
        CloudFormation stack creation events in the CloudFormation User Guide. If the stack doesn't exist, a
        ValidationError is returned.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_stacks(body, request_options=request_options))

    def import_stacks_to_stack_set(
        self,
        body: ActionImportStacksToStackSetRequest | ActionImportStacksToStackSetRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Import existing stacks into a new StackSets. Use the stack import operation to import up to 10 stacks into a
        new StackSet in the same account as the source stack or in a different administrator account and Region, by
        specifying the stack ID of the stack you intend to import.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidOperationException; LimitExceededException OperationIdAlreadyExistsException;
                OperationInProgressException; StaleRequestException StackNotFoundException; StackSetNotFoundException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.import_stacks_to_stack_set(body, request_options=request_options))

    def list_stacks(
        self,
        body: ActionListStacksRequest | ActionListStacksRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the summary information for stacks whose status matches the specified StackStatusFilter. Summary
        information for stacks that have been deleted is kept for 90 days after the stack is deleted. If no
        StackStatusFilter is specified, summary information for all stacks is returned (including existing stacks and
        stacks that have been deleted).

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_stacks(body, request_options=request_options))

    def update_stack(
        self,
        body: ActionUpdateStackRequest | ActionUpdateStackRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Updates a stack as specified in the template. After the call completes successfully, the stack update starts.
        You can check the status of the stack through the DescribeStacks action. To get a copy of the template for an
        existing stack, you can use the GetTemplate action. For more information about updating a stack and monitoring
        the progress of the update, see Managing Amazon Web Services resources as a single unit with CloudFormation
        stacks in the CloudFormation User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InsufficientCapabilitiesException; TokenAlreadyExistsException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.update_stack(body, request_options=request_options))

    @property
    def with_raw_response(self) -> StacksWithRawResponse:
        return self._with_raw_response


class AsyncStacks:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncStacksWithRawResponse(client, server, auth)

    async def create_stack(
        self,
        body: ActionCreateStackRequest | ActionCreateStackRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a stack as specified in the template. After the call completes successfully, the stack creation
        starts. You can check the status of the stack through the DescribeStacks operation. For more information about
        creating a stack and monitoring stack progress, see Managing Amazon Web Services resources as a single unit with
        CloudFormation stacks in the CloudFormation User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AlreadyExistsException; InsufficientCapabilitiesException; LimitExceededException;
                TokenAlreadyExistsException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_stack(body, request_options=request_options))

    async def delete_stack(
        self,
        body: ActionDeleteStackRequest | ActionDeleteStackRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a specified stack. Once the call completes successfully, stack deletion starts. Deleted stacks don't
        show up in the DescribeStacks operation if the deletion has been completed successfully. For more information
        about deleting a stack, see Delete a stack from the CloudFormation console in the CloudFormation User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: TokenAlreadyExistsException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_stack(body, request_options=request_options))

    async def describe_stacks(
        self,
        body: ActionDescribeStacksRequest | ActionDescribeStacksRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the description for the specified stack; if no stack name was specified, then it returns the
        description for all the stacks created. For more information about a stack's event history, see Understand
        CloudFormation stack creation events in the CloudFormation User Guide. If the stack doesn't exist, a
        ValidationError is returned.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_stacks(body, request_options=request_options))

    async def import_stacks_to_stack_set(
        self,
        body: ActionImportStacksToStackSetRequest | ActionImportStacksToStackSetRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Import existing stacks into a new StackSets. Use the stack import operation to import up to 10 stacks into a
        new StackSet in the same account as the source stack or in a different administrator account and Region, by
        specifying the stack ID of the stack you intend to import.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidOperationException; LimitExceededException OperationIdAlreadyExistsException;
                OperationInProgressException; StaleRequestException StackNotFoundException; StackSetNotFoundException
                ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.import_stacks_to_stack_set(body, request_options=request_options))

    async def list_stacks(
        self,
        body: ActionListStacksRequest | ActionListStacksRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the summary information for stacks whose status matches the specified StackStatusFilter. Summary
        information for stacks that have been deleted is kept for 90 days after the stack is deleted. If no
        StackStatusFilter is specified, summary information for all stacks is returned (including existing stacks and
        stacks that have been deleted).

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.list_stacks(body, request_options=request_options))

    async def update_stack(
        self,
        body: ActionUpdateStackRequest | ActionUpdateStackRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Updates a stack as specified in the template. After the call completes successfully, the stack update starts.
        You can check the status of the stack through the DescribeStacks action. To get a copy of the template for an
        existing stack, you can use the GetTemplate action. For more information about updating a stack and monitoring
        the progress of the update, see Managing Amazon Web Services resources as a single unit with CloudFormation
        stacks in the CloudFormation User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InsufficientCapabilitiesException; TokenAlreadyExistsException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.update_stack(body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncStacksWithRawResponse:
        return self._with_raw_response


class StacksWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_stack(
        self,
        body: ActionCreateStackRequest | ActionCreateStackRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateStackErrorBody]:
        """Creates a stack as specified in the template. After the call completes successfully, the stack creation
        starts. You can check the status of the stack through the DescribeStacks operation. For more information about
        creating a stack and monitoring stack progress, see Managing Amazon Web Services resources as a single unit with
        CloudFormation stacks in the CloudFormation User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateStack"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionCreateStackRequest | ActionCreateStackRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_stack_error_mapper,
            request_options=request_options,
        )

    def delete_stack(
        self,
        body: ActionDeleteStackRequest | ActionDeleteStackRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteStackErrorBody]:
        """Deletes a specified stack. Once the call completes successfully, stack deletion starts. Deleted stacks don't
        show up in the DescribeStacks operation if the deletion has been completed successfully. For more information
        about deleting a stack, see Delete a stack from the CloudFormation console in the CloudFormation User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteStack"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDeleteStackRequest | ActionDeleteStackRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_stack_error_mapper,
            request_options=request_options,
        )

    def describe_stacks(
        self,
        body: ActionDescribeStacksRequest | ActionDescribeStacksRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Returns the description for the specified stack; if no stack name was specified, then it returns the
        description for all the stacks created. For more information about a stack's event history, see Understand
        CloudFormation stack creation events in the CloudFormation User Guide. If the stack doesn't exist, a
        ValidationError is returned.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeStacks"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDescribeStacksRequest | ActionDescribeStacksRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def import_stacks_to_stack_set(
        self,
        body: ActionImportStacksToStackSetRequest | ActionImportStacksToStackSetRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ImportStacksToStackSetErrorBody]:
        """Import existing stacks into a new StackSets. Use the stack import operation to import up to 10 stacks into a
        new StackSet in the same account as the source stack or in a different administrator account and Region, by
        specifying the stack ID of the stack you intend to import.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ImportStacksToStackSet"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionImportStacksToStackSetRequest | ActionImportStacksToStackSetRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=import_stacks_to_stack_set_error_mapper,
            request_options=request_options,
        )

    def list_stacks(
        self,
        body: ActionListStacksRequest | ActionListStacksRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Returns the summary information for stacks whose status matches the specified StackStatusFilter. Summary
        information for stacks that have been deleted is kept for 90 days after the stack is deleted. If no
        StackStatusFilter is specified, summary information for all stacks is returned (including existing stacks and
        stacks that have been deleted).

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ListStacks"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionListStacksRequest | ActionListStacksRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def update_stack(
        self,
        body: ActionUpdateStackRequest | ActionUpdateStackRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateStackErrorBody]:
        """Updates a stack as specified in the template. After the call completes successfully, the stack update starts.
        You can check the status of the stack through the DescribeStacks action. To get a copy of the template for an
        existing stack, you can use the GetTemplate action. For more information about updating a stack and monitoring
        the progress of the update, see Managing Amazon Web Services resources as a single unit with CloudFormation
        stacks in the CloudFormation User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=UpdateStack"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionUpdateStackRequest | ActionUpdateStackRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_stack_error_mapper,
            request_options=request_options,
        )


class AsyncStacksWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_stack(
        self,
        body: ActionCreateStackRequest | ActionCreateStackRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateStackErrorBody]:
        """Creates a stack as specified in the template. After the call completes successfully, the stack creation
        starts. You can check the status of the stack through the DescribeStacks operation. For more information about
        creating a stack and monitoring stack progress, see Managing Amazon Web Services resources as a single unit with
        CloudFormation stacks in the CloudFormation User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateStack"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionCreateStackRequest | ActionCreateStackRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_stack_error_mapper,
            request_options=request_options,
        )

    async def delete_stack(
        self,
        body: ActionDeleteStackRequest | ActionDeleteStackRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteStackErrorBody]:
        """Deletes a specified stack. Once the call completes successfully, stack deletion starts. Deleted stacks don't
        show up in the DescribeStacks operation if the deletion has been completed successfully. For more information
        about deleting a stack, see Delete a stack from the CloudFormation console in the CloudFormation User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteStack"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDeleteStackRequest | ActionDeleteStackRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_stack_error_mapper,
            request_options=request_options,
        )

    async def describe_stacks(
        self,
        body: ActionDescribeStacksRequest | ActionDescribeStacksRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Returns the description for the specified stack; if no stack name was specified, then it returns the
        description for all the stacks created. For more information about a stack's event history, see Understand
        CloudFormation stack creation events in the CloudFormation User Guide. If the stack doesn't exist, a
        ValidationError is returned.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeStacks"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDescribeStacksRequest | ActionDescribeStacksRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def import_stacks_to_stack_set(
        self,
        body: ActionImportStacksToStackSetRequest | ActionImportStacksToStackSetRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ImportStacksToStackSetErrorBody]:
        """Import existing stacks into a new StackSets. Use the stack import operation to import up to 10 stacks into a
        new StackSet in the same account as the source stack or in a different administrator account and Region, by
        specifying the stack ID of the stack you intend to import.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ImportStacksToStackSet"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionImportStacksToStackSetRequest | ActionImportStacksToStackSetRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=import_stacks_to_stack_set_error_mapper,
            request_options=request_options,
        )

    async def list_stacks(
        self,
        body: ActionListStacksRequest | ActionListStacksRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Returns the summary information for stacks whose status matches the specified StackStatusFilter. Summary
        information for stacks that have been deleted is kept for 90 days after the stack is deleted. If no
        StackStatusFilter is specified, summary information for all stacks is returned (including existing stacks and
        stacks that have been deleted).

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ListStacks"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionListStacksRequest | ActionListStacksRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def update_stack(
        self,
        body: ActionUpdateStackRequest | ActionUpdateStackRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateStackErrorBody]:
        """Updates a stack as specified in the template. After the call completes successfully, the stack update starts.
        You can check the status of the stack through the DescribeStacks action. To get a copy of the template for an
        existing stack, you can use the GetTemplate action. For more information about updating a stack and monitoring
        the progress of the update, see Managing Amazon Web Services resources as a single unit with CloudFormation
        stacks in the CloudFormation User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=UpdateStack"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionUpdateStackRequest | ActionUpdateStackRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_stack_error_mapper,
            request_options=request_options,
        )
