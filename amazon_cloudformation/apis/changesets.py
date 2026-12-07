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
from ..errors.create_change_set_error import CreateChangeSetErrorBody, create_change_set_error_mapper
from ..errors.delete_change_set_error import DeleteChangeSetErrorBody, delete_change_set_error_mapper
from ..errors.describe_change_set_error import DescribeChangeSetErrorBody, describe_change_set_error_mapper
from ..errors.execute_change_set_error import ExecuteChangeSetErrorBody, execute_change_set_error_mapper
from ..models.action_create_change_set_request import ActionCreateChangeSetRequest, ActionCreateChangeSetRequestDict
from ..models.action_delete_change_set_request import ActionDeleteChangeSetRequest, ActionDeleteChangeSetRequestDict
from ..models.action_describe_change_set_request import (
    ActionDescribeChangeSetRequest,
    ActionDescribeChangeSetRequestDict,
)
from ..models.action_execute_change_set_request import ActionExecuteChangeSetRequest, ActionExecuteChangeSetRequestDict
from ..models.action_list_change_sets_request import ActionListChangeSetsRequest, ActionListChangeSetsRequestDict
from ..server.server import Server


class Changesets:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ChangesetsWithRawResponse(client, server, auth)

    def create_change_set(
        self,
        body: ActionCreateChangeSetRequest | ActionCreateChangeSetRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a list of changes that will be applied to a stack so that you can review the changes before executing
        them. You can create a change set for a stack that doesn't exist or an existing stack. If you create a change
        set for a stack that doesn't exist, the change set shows all of the resources that CloudFormation will create.
        If you create a change set for an existing stack, CloudFormation compares the stack's information with the
        information that you submit in the change set and lists the differences. Use change sets to understand which
        resources CloudFormation will create or change, and how it will change resources in an existing stack, before
        you create or update a stack. To create a change set for a stack that doesn't exist, for the ChangeSetType
        parameter, specify CREATE. To create a change set for an existing stack, specify UPDATE for the ChangeSetType
        parameter. To create a change set for an import operation, specify IMPORT for the ChangeSetType parameter. After
        the CreateChangeSet call successfully completes, CloudFormation starts creating the change set. To check the
        status of the change set or to review it, use the DescribeChangeSet action. When you are satisfied with

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AlreadyExistsException; InsufficientCapabilitiesException; LimitExceededException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.create_change_set(body, request_options=request_options))

    def delete_change_set(
        self,
        body: ActionDeleteChangeSetRequest | ActionDeleteChangeSetRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified change set. Deleting change sets ensures that no one executes the wrong change set. If
        the call successfully completes, CloudFormation successfully deleted the change set. If IncludeNestedStacks
        specifies True during the creation of the nested change set, then DeleteChangeSet will delete all change sets
        that belong to the stacks hierarchy and will also delete all change sets for nested stacks with the status of
        REVIEW_IN_PROGRESS.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidChangeSetStatusException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_change_set(body, request_options=request_options))

    def describe_change_set(
        self,
        body: ActionDescribeChangeSetRequest | ActionDescribeChangeSetRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the inputs for the change set and a list of changes that CloudFormation will make if you execute the
        change set. For more information, see Update CloudFormation stacks using change sets in the CloudFormation User
        Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ChangeSetNotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_change_set(body, request_options=request_options))

    def execute_change_set(
        self,
        body: ActionExecuteChangeSetRequest | ActionExecuteChangeSetRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Updates a stack using the input information that was provided when the specified change set was created.
        After the call successfully completes, CloudFormation starts updating the stack. Use the DescribeStacks action
        to view the status of the update. When you execute a change set, CloudFormation deletes all other change sets
        associated with the stack because they aren't valid for the updated stack. If a stack policy is associated with
        the stack, CloudFormation enforces the policy during the update. You can't specify a temporary stack policy that
        overrides the current policy. To create a change set for the entire stack hierarchy, IncludeNestedStacks must
        have been set to True.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ChangeSetNotFoundException InsufficientCapabilitiesException; InvalidChangeSetStatusException;
                TokenAlreadyExistsException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.execute_change_set(body, request_options=request_options))

    def list_change_sets(
        self,
        body: ActionListChangeSetsRequest | ActionListChangeSetsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the ID and status of each active change set for a stack. For example, CloudFormation lists change
        sets that are in the CREATE_IN_PROGRESS or CREATE_PENDING state.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_change_sets(body, request_options=request_options))

    @property
    def with_raw_response(self) -> ChangesetsWithRawResponse:
        return self._with_raw_response


class AsyncChangesets:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncChangesetsWithRawResponse(client, server, auth)

    async def create_change_set(
        self,
        body: ActionCreateChangeSetRequest | ActionCreateChangeSetRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a list of changes that will be applied to a stack so that you can review the changes before executing
        them. You can create a change set for a stack that doesn't exist or an existing stack. If you create a change
        set for a stack that doesn't exist, the change set shows all of the resources that CloudFormation will create.
        If you create a change set for an existing stack, CloudFormation compares the stack's information with the
        information that you submit in the change set and lists the differences. Use change sets to understand which
        resources CloudFormation will create or change, and how it will change resources in an existing stack, before
        you create or update a stack. To create a change set for a stack that doesn't exist, for the ChangeSetType
        parameter, specify CREATE. To create a change set for an existing stack, specify UPDATE for the ChangeSetType
        parameter. To create a change set for an import operation, specify IMPORT for the ChangeSetType parameter. After
        the CreateChangeSet call successfully completes, CloudFormation starts creating the change set. To check the
        status of the change set or to review it, use the DescribeChangeSet action. When you are satisfied with

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AlreadyExistsException; InsufficientCapabilitiesException; LimitExceededException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.create_change_set(body, request_options=request_options))

    async def delete_change_set(
        self,
        body: ActionDeleteChangeSetRequest | ActionDeleteChangeSetRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified change set. Deleting change sets ensures that no one executes the wrong change set. If
        the call successfully completes, CloudFormation successfully deleted the change set. If IncludeNestedStacks
        specifies True during the creation of the nested change set, then DeleteChangeSet will delete all change sets
        that belong to the stacks hierarchy and will also delete all change sets for nested stacks with the status of
        REVIEW_IN_PROGRESS.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidChangeSetStatusException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_change_set(body, request_options=request_options))

    async def describe_change_set(
        self,
        body: ActionDescribeChangeSetRequest | ActionDescribeChangeSetRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the inputs for the change set and a list of changes that CloudFormation will make if you execute the
        change set. For more information, see Update CloudFormation stacks using change sets in the CloudFormation User
        Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ChangeSetNotFoundException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_change_set(body, request_options=request_options))

    async def execute_change_set(
        self,
        body: ActionExecuteChangeSetRequest | ActionExecuteChangeSetRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Updates a stack using the input information that was provided when the specified change set was created.
        After the call successfully completes, CloudFormation starts updating the stack. Use the DescribeStacks action
        to view the status of the update. When you execute a change set, CloudFormation deletes all other change sets
        associated with the stack because they aren't valid for the updated stack. If a stack policy is associated with
        the stack, CloudFormation enforces the policy during the update. You can't specify a temporary stack policy that
        overrides the current policy. To create a change set for the entire stack hierarchy, IncludeNestedStacks must
        have been set to True.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ChangeSetNotFoundException InsufficientCapabilitiesException; InvalidChangeSetStatusException;
                TokenAlreadyExistsException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.execute_change_set(body, request_options=request_options))

    async def list_change_sets(
        self,
        body: ActionListChangeSetsRequest | ActionListChangeSetsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the ID and status of each active change set for a stack. For example, CloudFormation lists change
        sets that are in the CREATE_IN_PROGRESS or CREATE_PENDING state.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.list_change_sets(body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncChangesetsWithRawResponse:
        return self._with_raw_response


class ChangesetsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_change_set(
        self,
        body: ActionCreateChangeSetRequest | ActionCreateChangeSetRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateChangeSetErrorBody]:
        """Creates a list of changes that will be applied to a stack so that you can review the changes before executing
        them. You can create a change set for a stack that doesn't exist or an existing stack. If you create a change
        set for a stack that doesn't exist, the change set shows all of the resources that CloudFormation will create.
        If you create a change set for an existing stack, CloudFormation compares the stack's information with the
        information that you submit in the change set and lists the differences. Use change sets to understand which
        resources CloudFormation will create or change, and how it will change resources in an existing stack, before
        you create or update a stack. To create a change set for a stack that doesn't exist, for the ChangeSetType
        parameter, specify CREATE. To create a change set for an existing stack, specify UPDATE for the ChangeSetType
        parameter. To create a change set for an import operation, specify IMPORT for the ChangeSetType parameter. After
        the CreateChangeSet call successfully completes, CloudFormation starts creating the change set. To check the
        status of the change set or to review it, use the DescribeChangeSet action. When you are satisfied with

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateChangeSet"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionCreateChangeSetRequest | ActionCreateChangeSetRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_change_set_error_mapper,
            request_options=request_options,
        )

    def delete_change_set(
        self,
        body: ActionDeleteChangeSetRequest | ActionDeleteChangeSetRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteChangeSetErrorBody]:
        """Deletes the specified change set. Deleting change sets ensures that no one executes the wrong change set. If
        the call successfully completes, CloudFormation successfully deleted the change set. If IncludeNestedStacks
        specifies True during the creation of the nested change set, then DeleteChangeSet will delete all change sets
        that belong to the stacks hierarchy and will also delete all change sets for nested stacks with the status of
        REVIEW_IN_PROGRESS.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteChangeSet"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDeleteChangeSetRequest | ActionDeleteChangeSetRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_change_set_error_mapper,
            request_options=request_options,
        )

    def describe_change_set(
        self,
        body: ActionDescribeChangeSetRequest | ActionDescribeChangeSetRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeChangeSetErrorBody]:
        """Returns the inputs for the change set and a list of changes that CloudFormation will make if you execute the
        change set. For more information, see Update CloudFormation stacks using change sets in the CloudFormation User
        Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeChangeSet"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDescribeChangeSetRequest | ActionDescribeChangeSetRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_change_set_error_mapper,
            request_options=request_options,
        )

    def execute_change_set(
        self,
        body: ActionExecuteChangeSetRequest | ActionExecuteChangeSetRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ExecuteChangeSetErrorBody]:
        """Updates a stack using the input information that was provided when the specified change set was created.
        After the call successfully completes, CloudFormation starts updating the stack. Use the DescribeStacks action
        to view the status of the update. When you execute a change set, CloudFormation deletes all other change sets
        associated with the stack because they aren't valid for the updated stack. If a stack policy is associated with
        the stack, CloudFormation enforces the policy during the update. You can't specify a temporary stack policy that
        overrides the current policy. To create a change set for the entire stack hierarchy, IncludeNestedStacks must
        have been set to True.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ExecuteChangeSet"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionExecuteChangeSetRequest | ActionExecuteChangeSetRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=execute_change_set_error_mapper,
            request_options=request_options,
        )

    def list_change_sets(
        self,
        body: ActionListChangeSetsRequest | ActionListChangeSetsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Returns the ID and status of each active change set for a stack. For example, CloudFormation lists change
        sets that are in the CREATE_IN_PROGRESS or CREATE_PENDING state.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ListChangeSets"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionListChangeSetsRequest | ActionListChangeSetsRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncChangesetsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_change_set(
        self,
        body: ActionCreateChangeSetRequest | ActionCreateChangeSetRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateChangeSetErrorBody]:
        """Creates a list of changes that will be applied to a stack so that you can review the changes before executing
        them. You can create a change set for a stack that doesn't exist or an existing stack. If you create a change
        set for a stack that doesn't exist, the change set shows all of the resources that CloudFormation will create.
        If you create a change set for an existing stack, CloudFormation compares the stack's information with the
        information that you submit in the change set and lists the differences. Use change sets to understand which
        resources CloudFormation will create or change, and how it will change resources in an existing stack, before
        you create or update a stack. To create a change set for a stack that doesn't exist, for the ChangeSetType
        parameter, specify CREATE. To create a change set for an existing stack, specify UPDATE for the ChangeSetType
        parameter. To create a change set for an import operation, specify IMPORT for the ChangeSetType parameter. After
        the CreateChangeSet call successfully completes, CloudFormation starts creating the change set. To check the
        status of the change set or to review it, use the DescribeChangeSet action. When you are satisfied with

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateChangeSet"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionCreateChangeSetRequest | ActionCreateChangeSetRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_change_set_error_mapper,
            request_options=request_options,
        )

    async def delete_change_set(
        self,
        body: ActionDeleteChangeSetRequest | ActionDeleteChangeSetRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteChangeSetErrorBody]:
        """Deletes the specified change set. Deleting change sets ensures that no one executes the wrong change set. If
        the call successfully completes, CloudFormation successfully deleted the change set. If IncludeNestedStacks
        specifies True during the creation of the nested change set, then DeleteChangeSet will delete all change sets
        that belong to the stacks hierarchy and will also delete all change sets for nested stacks with the status of
        REVIEW_IN_PROGRESS.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteChangeSet"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDeleteChangeSetRequest | ActionDeleteChangeSetRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_change_set_error_mapper,
            request_options=request_options,
        )

    async def describe_change_set(
        self,
        body: ActionDescribeChangeSetRequest | ActionDescribeChangeSetRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeChangeSetErrorBody]:
        """Returns the inputs for the change set and a list of changes that CloudFormation will make if you execute the
        change set. For more information, see Update CloudFormation stacks using change sets in the CloudFormation User
        Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeChangeSet"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDescribeChangeSetRequest | ActionDescribeChangeSetRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_change_set_error_mapper,
            request_options=request_options,
        )

    async def execute_change_set(
        self,
        body: ActionExecuteChangeSetRequest | ActionExecuteChangeSetRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ExecuteChangeSetErrorBody]:
        """Updates a stack using the input information that was provided when the specified change set was created.
        After the call successfully completes, CloudFormation starts updating the stack. Use the DescribeStacks action
        to view the status of the update. When you execute a change set, CloudFormation deletes all other change sets
        associated with the stack because they aren't valid for the updated stack. If a stack policy is associated with
        the stack, CloudFormation enforces the policy during the update. You can't specify a temporary stack policy that
        overrides the current policy. To create a change set for the entire stack hierarchy, IncludeNestedStacks must
        have been set to True.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ExecuteChangeSet"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionExecuteChangeSetRequest | ActionExecuteChangeSetRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=execute_change_set_error_mapper,
            request_options=request_options,
        )

    async def list_change_sets(
        self,
        body: ActionListChangeSetsRequest | ActionListChangeSetsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Returns the ID and status of each active change set for a stack. For example, CloudFormation lists change
        sets that are in the CREATE_IN_PROGRESS or CREATE_PENDING state.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ListChangeSets"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionListChangeSetsRequest | ActionListChangeSetsRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )
