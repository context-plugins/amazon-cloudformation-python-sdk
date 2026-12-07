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
from ..errors.create_stack_set_error import CreateStackSetErrorBody, create_stack_set_error_mapper
from ..errors.delete_stack_set_error import DeleteStackSetErrorBody, delete_stack_set_error_mapper
from ..errors.describe_stack_set_error import DescribeStackSetErrorBody, describe_stack_set_error_mapper
from ..errors.update_stack_set_error import UpdateStackSetErrorBody, update_stack_set_error_mapper
from ..models.action_create_stack_set_request import ActionCreateStackSetRequest, ActionCreateStackSetRequestDict
from ..models.action_delete_stack_set_request import ActionDeleteStackSetRequest, ActionDeleteStackSetRequestDict
from ..models.action_describe_stack_set_request import ActionDescribeStackSetRequest, ActionDescribeStackSetRequestDict
from ..models.action_list_stack_sets_request import ActionListStackSetsRequest, ActionListStackSetsRequestDict
from ..models.action_update_stack_set_request import ActionUpdateStackSetRequest, ActionUpdateStackSetRequestDict
from ..server.server import Server


class StackSetApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = StackSetApiWithRawResponse(client, server, auth)

    def create_stack_set(
        self,
        body: ActionCreateStackSetRequest | ActionCreateStackSetRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a StackSet.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CreatedButModifiedException; NameAlreadyExistsException LimitExceededException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.create_stack_set(body, request_options=request_options))

    def delete_stack_set(
        self,
        body: ActionDeleteStackSetRequest | ActionDeleteStackSetRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a StackSet. Before you can delete a StackSet, all its member stack instances must be deleted. For
        more information about how to complete this, see DeleteStackInstances.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: OperationInProgressException; StackSetNotEmptyException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_stack_set(body, request_options=request_options))

    def describe_stack_set(
        self,
        body: ActionDescribeStackSetRequest | ActionDescribeStackSetRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the description of the specified StackSet. This API provides strongly consistent reads meaning it
        will always return the most up-to-date data.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: StackSetNotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_stack_set(body, request_options=request_options))

    def list_stack_sets(
        self,
        body: ActionListStackSetsRequest | ActionListStackSetsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns summary information about StackSets that are associated with the user. This API provides strongly
        consistent reads meaning it will always return the most up-to-date data. [Self-managed permissions] If you set
        the CallAs parameter to SELF while signed in to your Amazon Web Services account, ListStackSets returns all
        self-managed StackSets in your Amazon Web Services account. [Service-managed permissions] If you set the CallAs
        parameter to SELF while signed in to the organization's management account, ListStackSets returns all StackSets
        in the management account. [Service-managed permissions] If you set the CallAs parameter to DELEGATED_ADMIN
        while signed in to your member account, ListStackSets returns all StackSets with service-managed permissions in
        the management account.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_stack_sets(body, request_options=request_options))

    def update_stack_set(
        self,
        body: ActionUpdateStackSetRequest | ActionUpdateStackSetRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Updates the StackSet and associated stack instances in the specified accounts and Amazon Web Services
        Regions. Even if the StackSet operation created by updating the StackSet fails (completely or partially, below
        or above a specified failure tolerance), the StackSet is updated with your changes. Subsequent
        CreateStackInstances calls on the specified StackSet use the updated StackSet. The maximum number of
        organizational unit (OUs) supported by a UpdateStackSet operation is 50. If you need more than 50, consider the
        following options: Batch processing: If you don't want to expose your OU hierarchy, split up the operations into
        multiple calls with less than 50 OUs each. Parent OU strategy: If you don't mind exposing the OU hierarchy,
        target a parent OU that contains all desired child OUs.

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
        return unwrap(self._with_raw_response.update_stack_set(body, request_options=request_options))

    @property
    def with_raw_response(self) -> StackSetApiWithRawResponse:
        return self._with_raw_response


class AsyncStackSetApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncStackSetApiWithRawResponse(client, server, auth)

    async def create_stack_set(
        self,
        body: ActionCreateStackSetRequest | ActionCreateStackSetRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a StackSet.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CreatedButModifiedException; NameAlreadyExistsException LimitExceededException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.create_stack_set(body, request_options=request_options))

    async def delete_stack_set(
        self,
        body: ActionDeleteStackSetRequest | ActionDeleteStackSetRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a StackSet. Before you can delete a StackSet, all its member stack instances must be deleted. For
        more information about how to complete this, see DeleteStackInstances.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: OperationInProgressException; StackSetNotEmptyException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_stack_set(body, request_options=request_options))

    async def describe_stack_set(
        self,
        body: ActionDescribeStackSetRequest | ActionDescribeStackSetRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the description of the specified StackSet. This API provides strongly consistent reads meaning it
        will always return the most up-to-date data.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: StackSetNotFoundException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_stack_set(body, request_options=request_options))

    async def list_stack_sets(
        self,
        body: ActionListStackSetsRequest | ActionListStackSetsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns summary information about StackSets that are associated with the user. This API provides strongly
        consistent reads meaning it will always return the most up-to-date data. [Self-managed permissions] If you set
        the CallAs parameter to SELF while signed in to your Amazon Web Services account, ListStackSets returns all
        self-managed StackSets in your Amazon Web Services account. [Service-managed permissions] If you set the CallAs
        parameter to SELF while signed in to the organization's management account, ListStackSets returns all StackSets
        in the management account. [Service-managed permissions] If you set the CallAs parameter to DELEGATED_ADMIN
        while signed in to your member account, ListStackSets returns all StackSets with service-managed permissions in
        the management account.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.list_stack_sets(body, request_options=request_options))

    async def update_stack_set(
        self,
        body: ActionUpdateStackSetRequest | ActionUpdateStackSetRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Updates the StackSet and associated stack instances in the specified accounts and Amazon Web Services
        Regions. Even if the StackSet operation created by updating the StackSet fails (completely or partially, below
        or above a specified failure tolerance), the StackSet is updated with your changes. Subsequent
        CreateStackInstances calls on the specified StackSet use the updated StackSet. The maximum number of
        organizational unit (OUs) supported by a UpdateStackSet operation is 50. If you need more than 50, consider the
        following options: Batch processing: If you don't want to expose your OU hierarchy, split up the operations into
        multiple calls with less than 50 OUs each. Parent OU strategy: If you don't mind exposing the OU hierarchy,
        target a parent OU that contains all desired child OUs.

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
        return unwrap(await self._with_raw_response.update_stack_set(body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncStackSetApiWithRawResponse:
        return self._with_raw_response


class StackSetApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_stack_set(
        self,
        body: ActionCreateStackSetRequest | ActionCreateStackSetRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateStackSetErrorBody]:
        """Creates a StackSet.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateStackSet"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionCreateStackSetRequest | ActionCreateStackSetRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_stack_set_error_mapper,
            request_options=request_options,
        )

    def delete_stack_set(
        self,
        body: ActionDeleteStackSetRequest | ActionDeleteStackSetRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteStackSetErrorBody]:
        """Deletes a StackSet. Before you can delete a StackSet, all its member stack instances must be deleted. For
        more information about how to complete this, see DeleteStackInstances.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteStackSet"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDeleteStackSetRequest | ActionDeleteStackSetRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_stack_set_error_mapper,
            request_options=request_options,
        )

    def describe_stack_set(
        self,
        body: ActionDescribeStackSetRequest | ActionDescribeStackSetRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeStackSetErrorBody]:
        """Returns the description of the specified StackSet. This API provides strongly consistent reads meaning it
        will always return the most up-to-date data.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeStackSet"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDescribeStackSetRequest | ActionDescribeStackSetRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_stack_set_error_mapper,
            request_options=request_options,
        )

    def list_stack_sets(
        self,
        body: ActionListStackSetsRequest | ActionListStackSetsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Returns summary information about StackSets that are associated with the user. This API provides strongly
        consistent reads meaning it will always return the most up-to-date data. [Self-managed permissions] If you set
        the CallAs parameter to SELF while signed in to your Amazon Web Services account, ListStackSets returns all
        self-managed StackSets in your Amazon Web Services account. [Service-managed permissions] If you set the CallAs
        parameter to SELF while signed in to the organization's management account, ListStackSets returns all StackSets
        in the management account. [Service-managed permissions] If you set the CallAs parameter to DELEGATED_ADMIN
        while signed in to your member account, ListStackSets returns all StackSets with service-managed permissions in
        the management account.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ListStackSets"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionListStackSetsRequest | ActionListStackSetsRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def update_stack_set(
        self,
        body: ActionUpdateStackSetRequest | ActionUpdateStackSetRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateStackSetErrorBody]:
        """Updates the StackSet and associated stack instances in the specified accounts and Amazon Web Services
        Regions. Even if the StackSet operation created by updating the StackSet fails (completely or partially, below
        or above a specified failure tolerance), the StackSet is updated with your changes. Subsequent
        CreateStackInstances calls on the specified StackSet use the updated StackSet. The maximum number of
        organizational unit (OUs) supported by a UpdateStackSet operation is 50. If you need more than 50, consider the
        following options: Batch processing: If you don't want to expose your OU hierarchy, split up the operations into
        multiple calls with less than 50 OUs each. Parent OU strategy: If you don't mind exposing the OU hierarchy,
        target a parent OU that contains all desired child OUs.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=UpdateStackSet"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionUpdateStackSetRequest | ActionUpdateStackSetRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_stack_set_error_mapper,
            request_options=request_options,
        )


class AsyncStackSetApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_stack_set(
        self,
        body: ActionCreateStackSetRequest | ActionCreateStackSetRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateStackSetErrorBody]:
        """Creates a StackSet.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateStackSet"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionCreateStackSetRequest | ActionCreateStackSetRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_stack_set_error_mapper,
            request_options=request_options,
        )

    async def delete_stack_set(
        self,
        body: ActionDeleteStackSetRequest | ActionDeleteStackSetRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteStackSetErrorBody]:
        """Deletes a StackSet. Before you can delete a StackSet, all its member stack instances must be deleted. For
        more information about how to complete this, see DeleteStackInstances.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteStackSet"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDeleteStackSetRequest | ActionDeleteStackSetRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_stack_set_error_mapper,
            request_options=request_options,
        )

    async def describe_stack_set(
        self,
        body: ActionDescribeStackSetRequest | ActionDescribeStackSetRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeStackSetErrorBody]:
        """Returns the description of the specified StackSet. This API provides strongly consistent reads meaning it
        will always return the most up-to-date data.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeStackSet"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDescribeStackSetRequest | ActionDescribeStackSetRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_stack_set_error_mapper,
            request_options=request_options,
        )

    async def list_stack_sets(
        self,
        body: ActionListStackSetsRequest | ActionListStackSetsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Returns summary information about StackSets that are associated with the user. This API provides strongly
        consistent reads meaning it will always return the most up-to-date data. [Self-managed permissions] If you set
        the CallAs parameter to SELF while signed in to your Amazon Web Services account, ListStackSets returns all
        self-managed StackSets in your Amazon Web Services account. [Service-managed permissions] If you set the CallAs
        parameter to SELF while signed in to the organization's management account, ListStackSets returns all StackSets
        in the management account. [Service-managed permissions] If you set the CallAs parameter to DELEGATED_ADMIN
        while signed in to your member account, ListStackSets returns all StackSets with service-managed permissions in
        the management account.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ListStackSets"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionListStackSetsRequest | ActionListStackSetsRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def update_stack_set(
        self,
        body: ActionUpdateStackSetRequest | ActionUpdateStackSetRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateStackSetErrorBody]:
        """Updates the StackSet and associated stack instances in the specified accounts and Amazon Web Services
        Regions. Even if the StackSet operation created by updating the StackSet fails (completely or partially, below
        or above a specified failure tolerance), the StackSet is updated with your changes. Subsequent
        CreateStackInstances calls on the specified StackSet use the updated StackSet. The maximum number of
        organizational unit (OUs) supported by a UpdateStackSet operation is 50. If you need more than 50, consider the
        following options: Batch processing: If you don't want to expose your OU hierarchy, split up the operations into
        multiple calls with less than 50 OUs each. Parent OU strategy: If you don't mind exposing the OU hierarchy,
        target a parent OU that contains all desired child OUs.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=UpdateStackSet"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionUpdateStackSetRequest | ActionUpdateStackSetRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_stack_set_error_mapper,
            request_options=request_options,
        )
