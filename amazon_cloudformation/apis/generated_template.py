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
from ..errors.create_generated_template_error import (
    CreateGeneratedTemplateErrorBody,
    create_generated_template_error_mapper,
)
from ..errors.delete_generated_template_error import (
    DeleteGeneratedTemplateErrorBody,
    delete_generated_template_error_mapper,
)
from ..errors.describe_generated_template_error import (
    DescribeGeneratedTemplateErrorBody,
    describe_generated_template_error_mapper,
)
from ..errors.get_generated_template_error import GetGeneratedTemplateErrorBody, get_generated_template_error_mapper
from ..errors.update_generated_template_error import (
    UpdateGeneratedTemplateErrorBody,
    update_generated_template_error_mapper,
)
from ..models.action_create_generated_template_request import (
    ActionCreateGeneratedTemplateRequest,
    ActionCreateGeneratedTemplateRequestDict,
)
from ..models.action_delete_generated_template_request import (
    ActionDeleteGeneratedTemplateRequest,
    ActionDeleteGeneratedTemplateRequestDict,
)
from ..models.action_describe_generated_template_request import (
    ActionDescribeGeneratedTemplateRequest,
    ActionDescribeGeneratedTemplateRequestDict,
)
from ..models.action_get_generated_template_request import (
    ActionGetGeneratedTemplateRequest,
    ActionGetGeneratedTemplateRequestDict,
)
from ..models.action_list_generated_templates_request import (
    ActionListGeneratedTemplatesRequest,
    ActionListGeneratedTemplatesRequestDict,
)
from ..models.action_update_generated_template_request import (
    ActionUpdateGeneratedTemplateRequest,
    ActionUpdateGeneratedTemplateRequestDict,
)
from ..server.server import Server


class GeneratedTemplate:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = GeneratedTemplateWithRawResponse(client, server, auth)

    def create_generated_template(
        self,
        body: ActionCreateGeneratedTemplateRequest | ActionCreateGeneratedTemplateRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a template from existing resources that are not already managed with CloudFormation. You can check
        the status of the template generation using the DescribeGeneratedTemplate API action.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AlreadyExistsException; LimitExceededException ConcurrentResourcesLimitExceededException ``error``
                is ``RawError``."""
        return unwrap(self._with_raw_response.create_generated_template(body, request_options=request_options))

    def delete_generated_template(
        self,
        body: ActionDeleteGeneratedTemplateRequest | ActionDeleteGeneratedTemplateRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deleted a generated template.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentResourcesLimitExceededException GeneratedTemplateNotFoundException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.delete_generated_template(body, request_options=request_options))

    def describe_generated_template(
        self,
        body: ActionDescribeGeneratedTemplateRequest | ActionDescribeGeneratedTemplateRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Describes a generated template. The output includes details about the progress of the creation of a generated
        template started by a CreateGeneratedTemplate API action or the update of a generated template started with an
        UpdateGeneratedTemplate API action.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: GeneratedTemplateNotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_generated_template(body, request_options=request_options))

    def get_generated_template(
        self,
        body: ActionGetGeneratedTemplateRequest | ActionGetGeneratedTemplateRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves a generated template. If the template is in an InProgress or Pending status then the template
        returned will be the template when the template was last in a Complete status. If the template has not yet been
        in a Complete status then an empty template will be returned.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: GeneratedTemplateNotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_generated_template(body, request_options=request_options))

    def list_generated_templates(
        self,
        body: ActionListGeneratedTemplatesRequest | ActionListGeneratedTemplatesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Lists your generated templates in this Region.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_generated_templates(body, request_options=request_options))

    def update_generated_template(
        self,
        body: ActionUpdateGeneratedTemplateRequest | ActionUpdateGeneratedTemplateRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Updates a generated template. This can be used to change the name, add and remove resources, refresh
        resources, and change the DeletionPolicy and UpdateReplacePolicy settings. You can check the status of the
        update to the generated template using the DescribeGeneratedTemplate API action.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AlreadyExistsException; LimitExceededException GeneratedTemplateNotFoundException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.update_generated_template(body, request_options=request_options))

    @property
    def with_raw_response(self) -> GeneratedTemplateWithRawResponse:
        return self._with_raw_response


class AsyncGeneratedTemplate:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncGeneratedTemplateWithRawResponse(client, server, auth)

    async def create_generated_template(
        self,
        body: ActionCreateGeneratedTemplateRequest | ActionCreateGeneratedTemplateRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a template from existing resources that are not already managed with CloudFormation. You can check
        the status of the template generation using the DescribeGeneratedTemplate API action.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AlreadyExistsException; LimitExceededException ConcurrentResourcesLimitExceededException ``error``
                is ``RawError``."""
        return unwrap(await self._with_raw_response.create_generated_template(body, request_options=request_options))

    async def delete_generated_template(
        self,
        body: ActionDeleteGeneratedTemplateRequest | ActionDeleteGeneratedTemplateRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deleted a generated template.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentResourcesLimitExceededException GeneratedTemplateNotFoundException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.delete_generated_template(body, request_options=request_options))

    async def describe_generated_template(
        self,
        body: ActionDescribeGeneratedTemplateRequest | ActionDescribeGeneratedTemplateRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Describes a generated template. The output includes details about the progress of the creation of a generated
        template started by a CreateGeneratedTemplate API action or the update of a generated template started with an
        UpdateGeneratedTemplate API action.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: GeneratedTemplateNotFoundException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_generated_template(body, request_options=request_options))

    async def get_generated_template(
        self,
        body: ActionGetGeneratedTemplateRequest | ActionGetGeneratedTemplateRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves a generated template. If the template is in an InProgress or Pending status then the template
        returned will be the template when the template was last in a Complete status. If the template has not yet been
        in a Complete status then an empty template will be returned.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: GeneratedTemplateNotFoundException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_generated_template(body, request_options=request_options))

    async def list_generated_templates(
        self,
        body: ActionListGeneratedTemplatesRequest | ActionListGeneratedTemplatesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists your generated templates in this Region.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.list_generated_templates(body, request_options=request_options))

    async def update_generated_template(
        self,
        body: ActionUpdateGeneratedTemplateRequest | ActionUpdateGeneratedTemplateRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Updates a generated template. This can be used to change the name, add and remove resources, refresh
        resources, and change the DeletionPolicy and UpdateReplacePolicy settings. You can check the status of the
        update to the generated template using the DescribeGeneratedTemplate API action.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AlreadyExistsException; LimitExceededException GeneratedTemplateNotFoundException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.update_generated_template(body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncGeneratedTemplateWithRawResponse:
        return self._with_raw_response


class GeneratedTemplateWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_generated_template(
        self,
        body: ActionCreateGeneratedTemplateRequest | ActionCreateGeneratedTemplateRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateGeneratedTemplateErrorBody]:
        """Creates a template from existing resources that are not already managed with CloudFormation. You can check
        the status of the template generation using the DescribeGeneratedTemplate API action.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateGeneratedTemplate"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionCreateGeneratedTemplateRequest | ActionCreateGeneratedTemplateRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_generated_template_error_mapper,
            request_options=request_options,
        )

    def delete_generated_template(
        self,
        body: ActionDeleteGeneratedTemplateRequest | ActionDeleteGeneratedTemplateRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteGeneratedTemplateErrorBody]:
        """Deleted a generated template.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteGeneratedTemplate"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDeleteGeneratedTemplateRequest | ActionDeleteGeneratedTemplateRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_generated_template_error_mapper,
            request_options=request_options,
        )

    def describe_generated_template(
        self,
        body: ActionDescribeGeneratedTemplateRequest | ActionDescribeGeneratedTemplateRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeGeneratedTemplateErrorBody]:
        """Describes a generated template. The output includes details about the progress of the creation of a generated
        template started by a CreateGeneratedTemplate API action or the update of a generated template started with an
        UpdateGeneratedTemplate API action.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeGeneratedTemplate"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeGeneratedTemplateRequest | ActionDescribeGeneratedTemplateRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_generated_template_error_mapper,
            request_options=request_options,
        )

    def get_generated_template(
        self,
        body: ActionGetGeneratedTemplateRequest | ActionGetGeneratedTemplateRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetGeneratedTemplateErrorBody]:
        """Retrieves a generated template. If the template is in an InProgress or Pending status then the template
        returned will be the template when the template was last in a Complete status. If the template has not yet been
        in a Complete status then an empty template will be returned.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=GetGeneratedTemplate"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionGetGeneratedTemplateRequest | ActionGetGeneratedTemplateRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_generated_template_error_mapper,
            request_options=request_options,
        )

    def list_generated_templates(
        self,
        body: ActionListGeneratedTemplatesRequest | ActionListGeneratedTemplatesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Lists your generated templates in this Region.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ListGeneratedTemplates"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionListGeneratedTemplatesRequest | ActionListGeneratedTemplatesRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def update_generated_template(
        self,
        body: ActionUpdateGeneratedTemplateRequest | ActionUpdateGeneratedTemplateRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateGeneratedTemplateErrorBody]:
        """Updates a generated template. This can be used to change the name, add and remove resources, refresh
        resources, and change the DeletionPolicy and UpdateReplacePolicy settings. You can check the status of the
        update to the generated template using the DescribeGeneratedTemplate API action.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=UpdateGeneratedTemplate"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionUpdateGeneratedTemplateRequest | ActionUpdateGeneratedTemplateRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_generated_template_error_mapper,
            request_options=request_options,
        )


class AsyncGeneratedTemplateWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_generated_template(
        self,
        body: ActionCreateGeneratedTemplateRequest | ActionCreateGeneratedTemplateRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateGeneratedTemplateErrorBody]:
        """Creates a template from existing resources that are not already managed with CloudFormation. You can check
        the status of the template generation using the DescribeGeneratedTemplate API action.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateGeneratedTemplate"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionCreateGeneratedTemplateRequest | ActionCreateGeneratedTemplateRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_generated_template_error_mapper,
            request_options=request_options,
        )

    async def delete_generated_template(
        self,
        body: ActionDeleteGeneratedTemplateRequest | ActionDeleteGeneratedTemplateRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteGeneratedTemplateErrorBody]:
        """Deleted a generated template.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteGeneratedTemplate"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDeleteGeneratedTemplateRequest | ActionDeleteGeneratedTemplateRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_generated_template_error_mapper,
            request_options=request_options,
        )

    async def describe_generated_template(
        self,
        body: ActionDescribeGeneratedTemplateRequest | ActionDescribeGeneratedTemplateRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeGeneratedTemplateErrorBody]:
        """Describes a generated template. The output includes details about the progress of the creation of a generated
        template started by a CreateGeneratedTemplate API action or the update of a generated template started with an
        UpdateGeneratedTemplate API action.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeGeneratedTemplate"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeGeneratedTemplateRequest | ActionDescribeGeneratedTemplateRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_generated_template_error_mapper,
            request_options=request_options,
        )

    async def get_generated_template(
        self,
        body: ActionGetGeneratedTemplateRequest | ActionGetGeneratedTemplateRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetGeneratedTemplateErrorBody]:
        """Retrieves a generated template. If the template is in an InProgress or Pending status then the template
        returned will be the template when the template was last in a Complete status. If the template has not yet been
        in a Complete status then an empty template will be returned.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=GetGeneratedTemplate"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionGetGeneratedTemplateRequest | ActionGetGeneratedTemplateRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_generated_template_error_mapper,
            request_options=request_options,
        )

    async def list_generated_templates(
        self,
        body: ActionListGeneratedTemplatesRequest | ActionListGeneratedTemplatesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Lists your generated templates in this Region.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ListGeneratedTemplates"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionListGeneratedTemplatesRequest | ActionListGeneratedTemplatesRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def update_generated_template(
        self,
        body: ActionUpdateGeneratedTemplateRequest | ActionUpdateGeneratedTemplateRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateGeneratedTemplateErrorBody]:
        """Updates a generated template. This can be used to change the name, add and remove resources, refresh
        resources, and change the DeletionPolicy and UpdateReplacePolicy settings. You can check the status of the
        update to the generated template using the DescribeGeneratedTemplate API action.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=UpdateGeneratedTemplate"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionUpdateGeneratedTemplateRequest | ActionUpdateGeneratedTemplateRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_generated_template_error_mapper,
            request_options=request_options,
        )
