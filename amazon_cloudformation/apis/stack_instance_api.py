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
from ..errors.create_stack_instances_error import CreateStackInstancesErrorBody, create_stack_instances_error_mapper
from ..errors.delete_stack_instances_error import DeleteStackInstancesErrorBody, delete_stack_instances_error_mapper
from ..errors.describe_stack_instance_error import DescribeStackInstanceErrorBody, describe_stack_instance_error_mapper
from ..errors.list_stack_instances_error import ListStackInstancesErrorBody, list_stack_instances_error_mapper
from ..errors.update_stack_instances_error import UpdateStackInstancesErrorBody, update_stack_instances_error_mapper
from ..models.action_create_stack_instances_request import (
    ActionCreateStackInstancesRequest,
    ActionCreateStackInstancesRequestDict,
)
from ..models.action_delete_stack_instances_request import (
    ActionDeleteStackInstancesRequest,
    ActionDeleteStackInstancesRequestDict,
)
from ..models.action_describe_stack_instance_request import (
    ActionDescribeStackInstanceRequest,
    ActionDescribeStackInstanceRequestDict,
)
from ..models.action_list_stack_instances_request import (
    ActionListStackInstancesRequest,
    ActionListStackInstancesRequestDict,
)
from ..models.action_update_stack_instances_request import (
    ActionUpdateStackInstancesRequest,
    ActionUpdateStackInstancesRequestDict,
)
from ..server.server import Server


class StackInstanceApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = StackInstanceApiWithRawResponse(client, server, auth)

    def create_stack_instances(
        self,
        body: ActionCreateStackInstancesRequest | ActionCreateStackInstancesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates stack instances for the specified accounts, within the specified Amazon Web Services Regions. A stack
        instance refers to a stack in a specific account and Region. You must specify at least one value for either
        Accounts or DeploymentTargets, and you must specify at least one value for Regions. The maximum number of
        organizational unit (OUs) supported by a CreateStackInstances operation is 50. If you need more than 50,
        consider the following options: Batch processing: If you don't want to expose your OU hierarchy, split up the
        operations into multiple calls with less than 50 OUs each. Parent OU strategy: If you don't mind exposing the OU
        hierarchy, target a parent OU that contains all desired child OUs.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidOperationException; LimitExceededException OperationIdAlreadyExistsException;
                OperationInProgressException; StaleRequestException StackSetNotFoundException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.create_stack_instances(body, request_options=request_options))

    def delete_stack_instances(
        self,
        body: ActionDeleteStackInstancesRequest | ActionDeleteStackInstancesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes stack instances for the specified accounts, in the specified Amazon Web Services Regions. The maximum
        number of organizational unit (OUs) supported by a DeleteStackInstances operation is 50. If you need more than
        50, consider the following options: Batch processing: If you don't want to expose your OU hierarchy, split up
        the operations into multiple calls with less than 50 OUs each. Parent OU strategy: If you don't mind exposing
        the OU hierarchy, target a parent OU that contains all desired child OUs.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidOperationException OperationIdAlreadyExistsException; OperationInProgressException;
                StaleRequestException StackSetNotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_stack_instances(body, request_options=request_options))

    def describe_stack_instance(
        self,
        body: ActionDescribeStackInstanceRequest | ActionDescribeStackInstanceRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the stack instance that's associated with the specified StackSet, Amazon Web Services account, and
        Amazon Web Services Region. For a list of stack instances that are associated with a specific StackSet, use
        ListStackInstances.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: StackInstanceNotFoundException; StackSetNotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_stack_instance(body, request_options=request_options))

    def list_stack_instances(
        self,
        body: ActionListStackInstancesRequest | ActionListStackInstancesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns summary information about stack instances that are associated with the specified StackSet. You can
        filter for stack instances that are associated with a specific Amazon Web Services account name or Region, or
        that have a specific status.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: StackSetNotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_stack_instances(body, request_options=request_options))

    def update_stack_instances(
        self,
        body: ActionUpdateStackInstancesRequest | ActionUpdateStackInstancesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Updates the parameter values for stack instances for the specified accounts, within the specified Amazon Web
        Services Regions. A stack instance refers to a stack in a specific account and Region. You can only update stack
        instances in Amazon Web Services Regions and accounts where they already exist; to create additional stack
        instances, use CreateStackInstances. During StackSet updates, any parameters overridden for a stack instance
        aren't updated, but retain their overridden value. You can only update the parameter values that are specified
        in the StackSet. To add or delete a parameter itself, use UpdateStackSet to update the StackSet template. If you
        add a parameter to a template, before you can override the parameter value specified in the StackSet you must
        first use UpdateStackSet to update all stack instances with the updated template and parameter value specified
        in the StackSet. Once a stack instance has been updated with the new parameter, you can then override the
        parameter value using UpdateStackInstances. The maximum number of organizational unit (OUs) supported by a
        UpdateStackInstances operation is 50. If you need more than 50, consider the following options: Batch pr

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidOperationException OperationIdAlreadyExistsException; OperationInProgressException;
                StaleRequestException StackInstanceNotFoundException; StackSetNotFoundException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.update_stack_instances(body, request_options=request_options))

    @property
    def with_raw_response(self) -> StackInstanceApiWithRawResponse:
        return self._with_raw_response


class AsyncStackInstanceApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncStackInstanceApiWithRawResponse(client, server, auth)

    async def create_stack_instances(
        self,
        body: ActionCreateStackInstancesRequest | ActionCreateStackInstancesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates stack instances for the specified accounts, within the specified Amazon Web Services Regions. A stack
        instance refers to a stack in a specific account and Region. You must specify at least one value for either
        Accounts or DeploymentTargets, and you must specify at least one value for Regions. The maximum number of
        organizational unit (OUs) supported by a CreateStackInstances operation is 50. If you need more than 50,
        consider the following options: Batch processing: If you don't want to expose your OU hierarchy, split up the
        operations into multiple calls with less than 50 OUs each. Parent OU strategy: If you don't mind exposing the OU
        hierarchy, target a parent OU that contains all desired child OUs.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidOperationException; LimitExceededException OperationIdAlreadyExistsException;
                OperationInProgressException; StaleRequestException StackSetNotFoundException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.create_stack_instances(body, request_options=request_options))

    async def delete_stack_instances(
        self,
        body: ActionDeleteStackInstancesRequest | ActionDeleteStackInstancesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes stack instances for the specified accounts, in the specified Amazon Web Services Regions. The maximum
        number of organizational unit (OUs) supported by a DeleteStackInstances operation is 50. If you need more than
        50, consider the following options: Batch processing: If you don't want to expose your OU hierarchy, split up
        the operations into multiple calls with less than 50 OUs each. Parent OU strategy: If you don't mind exposing
        the OU hierarchy, target a parent OU that contains all desired child OUs.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidOperationException OperationIdAlreadyExistsException; OperationInProgressException;
                StaleRequestException StackSetNotFoundException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_stack_instances(body, request_options=request_options))

    async def describe_stack_instance(
        self,
        body: ActionDescribeStackInstanceRequest | ActionDescribeStackInstanceRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the stack instance that's associated with the specified StackSet, Amazon Web Services account, and
        Amazon Web Services Region. For a list of stack instances that are associated with a specific StackSet, use
        ListStackInstances.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: StackInstanceNotFoundException; StackSetNotFoundException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_stack_instance(body, request_options=request_options))

    async def list_stack_instances(
        self,
        body: ActionListStackInstancesRequest | ActionListStackInstancesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns summary information about stack instances that are associated with the specified StackSet. You can
        filter for stack instances that are associated with a specific Amazon Web Services account name or Region, or
        that have a specific status.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: StackSetNotFoundException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.list_stack_instances(body, request_options=request_options))

    async def update_stack_instances(
        self,
        body: ActionUpdateStackInstancesRequest | ActionUpdateStackInstancesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Updates the parameter values for stack instances for the specified accounts, within the specified Amazon Web
        Services Regions. A stack instance refers to a stack in a specific account and Region. You can only update stack
        instances in Amazon Web Services Regions and accounts where they already exist; to create additional stack
        instances, use CreateStackInstances. During StackSet updates, any parameters overridden for a stack instance
        aren't updated, but retain their overridden value. You can only update the parameter values that are specified
        in the StackSet. To add or delete a parameter itself, use UpdateStackSet to update the StackSet template. If you
        add a parameter to a template, before you can override the parameter value specified in the StackSet you must
        first use UpdateStackSet to update all stack instances with the updated template and parameter value specified
        in the StackSet. Once a stack instance has been updated with the new parameter, you can then override the
        parameter value using UpdateStackInstances. The maximum number of organizational unit (OUs) supported by a
        UpdateStackInstances operation is 50. If you need more than 50, consider the following options: Batch pr

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidOperationException OperationIdAlreadyExistsException; OperationInProgressException;
                StaleRequestException StackInstanceNotFoundException; StackSetNotFoundException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.update_stack_instances(body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncStackInstanceApiWithRawResponse:
        return self._with_raw_response


class StackInstanceApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_stack_instances(
        self,
        body: ActionCreateStackInstancesRequest | ActionCreateStackInstancesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateStackInstancesErrorBody]:
        """Creates stack instances for the specified accounts, within the specified Amazon Web Services Regions. A stack
        instance refers to a stack in a specific account and Region. You must specify at least one value for either
        Accounts or DeploymentTargets, and you must specify at least one value for Regions. The maximum number of
        organizational unit (OUs) supported by a CreateStackInstances operation is 50. If you need more than 50,
        consider the following options: Batch processing: If you don't want to expose your OU hierarchy, split up the
        operations into multiple calls with less than 50 OUs each. Parent OU strategy: If you don't mind exposing the OU
        hierarchy, target a parent OU that contains all desired child OUs.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateStackInstances"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionCreateStackInstancesRequest | ActionCreateStackInstancesRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_stack_instances_error_mapper,
            request_options=request_options,
        )

    def delete_stack_instances(
        self,
        body: ActionDeleteStackInstancesRequest | ActionDeleteStackInstancesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteStackInstancesErrorBody]:
        """Deletes stack instances for the specified accounts, in the specified Amazon Web Services Regions. The maximum
        number of organizational unit (OUs) supported by a DeleteStackInstances operation is 50. If you need more than
        50, consider the following options: Batch processing: If you don't want to expose your OU hierarchy, split up
        the operations into multiple calls with less than 50 OUs each. Parent OU strategy: If you don't mind exposing
        the OU hierarchy, target a parent OU that contains all desired child OUs.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteStackInstances"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDeleteStackInstancesRequest | ActionDeleteStackInstancesRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_stack_instances_error_mapper,
            request_options=request_options,
        )

    def describe_stack_instance(
        self,
        body: ActionDescribeStackInstanceRequest | ActionDescribeStackInstanceRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeStackInstanceErrorBody]:
        """Returns the stack instance that's associated with the specified StackSet, Amazon Web Services account, and
        Amazon Web Services Region. For a list of stack instances that are associated with a specific StackSet, use
        ListStackInstances.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeStackInstance"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeStackInstanceRequest | ActionDescribeStackInstanceRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_stack_instance_error_mapper,
            request_options=request_options,
        )

    def list_stack_instances(
        self,
        body: ActionListStackInstancesRequest | ActionListStackInstancesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListStackInstancesErrorBody]:
        """Returns summary information about stack instances that are associated with the specified StackSet. You can
        filter for stack instances that are associated with a specific Amazon Web Services account name or Region, or
        that have a specific status.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ListStackInstances"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionListStackInstancesRequest | ActionListStackInstancesRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_stack_instances_error_mapper,
            request_options=request_options,
        )

    def update_stack_instances(
        self,
        body: ActionUpdateStackInstancesRequest | ActionUpdateStackInstancesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateStackInstancesErrorBody]:
        """Updates the parameter values for stack instances for the specified accounts, within the specified Amazon Web
        Services Regions. A stack instance refers to a stack in a specific account and Region. You can only update stack
        instances in Amazon Web Services Regions and accounts where they already exist; to create additional stack
        instances, use CreateStackInstances. During StackSet updates, any parameters overridden for a stack instance
        aren't updated, but retain their overridden value. You can only update the parameter values that are specified
        in the StackSet. To add or delete a parameter itself, use UpdateStackSet to update the StackSet template. If you
        add a parameter to a template, before you can override the parameter value specified in the StackSet you must
        first use UpdateStackSet to update all stack instances with the updated template and parameter value specified
        in the StackSet. Once a stack instance has been updated with the new parameter, you can then override the
        parameter value using UpdateStackInstances. The maximum number of organizational unit (OUs) supported by a
        UpdateStackInstances operation is 50. If you need more than 50, consider the following options: Batch pr

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=UpdateStackInstances"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionUpdateStackInstancesRequest | ActionUpdateStackInstancesRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_stack_instances_error_mapper,
            request_options=request_options,
        )


class AsyncStackInstanceApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_stack_instances(
        self,
        body: ActionCreateStackInstancesRequest | ActionCreateStackInstancesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateStackInstancesErrorBody]:
        """Creates stack instances for the specified accounts, within the specified Amazon Web Services Regions. A stack
        instance refers to a stack in a specific account and Region. You must specify at least one value for either
        Accounts or DeploymentTargets, and you must specify at least one value for Regions. The maximum number of
        organizational unit (OUs) supported by a CreateStackInstances operation is 50. If you need more than 50,
        consider the following options: Batch processing: If you don't want to expose your OU hierarchy, split up the
        operations into multiple calls with less than 50 OUs each. Parent OU strategy: If you don't mind exposing the OU
        hierarchy, target a parent OU that contains all desired child OUs.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateStackInstances"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionCreateStackInstancesRequest | ActionCreateStackInstancesRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_stack_instances_error_mapper,
            request_options=request_options,
        )

    async def delete_stack_instances(
        self,
        body: ActionDeleteStackInstancesRequest | ActionDeleteStackInstancesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteStackInstancesErrorBody]:
        """Deletes stack instances for the specified accounts, in the specified Amazon Web Services Regions. The maximum
        number of organizational unit (OUs) supported by a DeleteStackInstances operation is 50. If you need more than
        50, consider the following options: Batch processing: If you don't want to expose your OU hierarchy, split up
        the operations into multiple calls with less than 50 OUs each. Parent OU strategy: If you don't mind exposing
        the OU hierarchy, target a parent OU that contains all desired child OUs.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteStackInstances"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDeleteStackInstancesRequest | ActionDeleteStackInstancesRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_stack_instances_error_mapper,
            request_options=request_options,
        )

    async def describe_stack_instance(
        self,
        body: ActionDescribeStackInstanceRequest | ActionDescribeStackInstanceRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeStackInstanceErrorBody]:
        """Returns the stack instance that's associated with the specified StackSet, Amazon Web Services account, and
        Amazon Web Services Region. For a list of stack instances that are associated with a specific StackSet, use
        ListStackInstances.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeStackInstance"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeStackInstanceRequest | ActionDescribeStackInstanceRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_stack_instance_error_mapper,
            request_options=request_options,
        )

    async def list_stack_instances(
        self,
        body: ActionListStackInstancesRequest | ActionListStackInstancesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListStackInstancesErrorBody]:
        """Returns summary information about stack instances that are associated with the specified StackSet. You can
        filter for stack instances that are associated with a specific Amazon Web Services account name or Region, or
        that have a specific status.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ListStackInstances"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionListStackInstancesRequest | ActionListStackInstancesRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_stack_instances_error_mapper,
            request_options=request_options,
        )

    async def update_stack_instances(
        self,
        body: ActionUpdateStackInstancesRequest | ActionUpdateStackInstancesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateStackInstancesErrorBody]:
        """Updates the parameter values for stack instances for the specified accounts, within the specified Amazon Web
        Services Regions. A stack instance refers to a stack in a specific account and Region. You can only update stack
        instances in Amazon Web Services Regions and accounts where they already exist; to create additional stack
        instances, use CreateStackInstances. During StackSet updates, any parameters overridden for a stack instance
        aren't updated, but retain their overridden value. You can only update the parameter values that are specified
        in the StackSet. To add or delete a parameter itself, use UpdateStackSet to update the StackSet template. If you
        add a parameter to a template, before you can override the parameter value specified in the StackSet you must
        first use UpdateStackSet to update all stack instances with the updated template and parameter value specified
        in the StackSet. Once a stack instance has been updated with the new parameter, you can then override the
        parameter value using UpdateStackInstances. The maximum number of organizational unit (OUs) supported by a
        UpdateStackInstances operation is 50. If you need more than 50, consider the following options: Batch pr

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=UpdateStackInstances"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionUpdateStackInstancesRequest | ActionUpdateStackInstancesRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_stack_instances_error_mapper,
            request_options=request_options,
        )
