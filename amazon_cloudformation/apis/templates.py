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
from ..errors.get_template_error import GetTemplateErrorBody, get_template_error_mapper
from ..errors.get_template_summary2_error import GetTemplateSummary2ErrorBody, get_template_summary2_error_mapper
from ..models.action_get_template_request import ActionGetTemplateRequest, ActionGetTemplateRequestDict
from ..models.action_get_template_summary_request import (
    ActionGetTemplateSummaryRequest,
    ActionGetTemplateSummaryRequestDict,
)
from ..models.action_validate_template_request import ActionValidateTemplateRequest, ActionValidateTemplateRequestDict
from ..server.server import Server


class Templates:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = TemplatesWithRawResponse(client, server, auth)

    def get_template(
        self,
        body: ActionGetTemplateRequest | ActionGetTemplateRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the template body for a specified stack. You can get the template for running or deleted stacks. For
        deleted stacks, GetTemplate returns the template for up to 90 days after the stack has been deleted. If the
        template doesn't exist, a ValidationError is returned.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ChangeSetNotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_template(body, request_options=request_options))

    def get_template_summary2(
        self,
        body: ActionGetTemplateSummaryRequest | ActionGetTemplateSummaryRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns information about a new or existing template. The GetTemplateSummary action is useful for viewing
        parameter information, such as default parameter values and parameter types, before you create or update a stack
        or StackSet. You can use the GetTemplateSummary action when you submit a template, or you can get template
        information for a StackSet, or a running or deleted stack. For deleted stacks, GetTemplateSummary returns the
        template information for up to 90 days after the stack has been deleted. If the template doesn't exist, a
        ValidationError is returned.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: StackSetNotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_template_summary2(body, request_options=request_options))

    def validate_template(
        self,
        body: ActionValidateTemplateRequest | ActionValidateTemplateRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Validates a specified template. CloudFormation first checks if the template is valid JSON. If it isn't,
        CloudFormation checks if the template is valid YAML. If both these checks fail, CloudFormation returns a
        template validation error.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.validate_template(body, request_options=request_options))

    @property
    def with_raw_response(self) -> TemplatesWithRawResponse:
        return self._with_raw_response


class AsyncTemplates:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncTemplatesWithRawResponse(client, server, auth)

    async def get_template(
        self,
        body: ActionGetTemplateRequest | ActionGetTemplateRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the template body for a specified stack. You can get the template for running or deleted stacks. For
        deleted stacks, GetTemplate returns the template for up to 90 days after the stack has been deleted. If the
        template doesn't exist, a ValidationError is returned.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ChangeSetNotFoundException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_template(body, request_options=request_options))

    async def get_template_summary2(
        self,
        body: ActionGetTemplateSummaryRequest | ActionGetTemplateSummaryRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns information about a new or existing template. The GetTemplateSummary action is useful for viewing
        parameter information, such as default parameter values and parameter types, before you create or update a stack
        or StackSet. You can use the GetTemplateSummary action when you submit a template, or you can get template
        information for a StackSet, or a running or deleted stack. For deleted stacks, GetTemplateSummary returns the
        template information for up to 90 days after the stack has been deleted. If the template doesn't exist, a
        ValidationError is returned.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: StackSetNotFoundException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_template_summary2(body, request_options=request_options))

    async def validate_template(
        self,
        body: ActionValidateTemplateRequest | ActionValidateTemplateRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Validates a specified template. CloudFormation first checks if the template is valid JSON. If it isn't,
        CloudFormation checks if the template is valid YAML. If both these checks fail, CloudFormation returns a
        template validation error.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.validate_template(body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncTemplatesWithRawResponse:
        return self._with_raw_response


class TemplatesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_template(
        self,
        body: ActionGetTemplateRequest | ActionGetTemplateRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetTemplateErrorBody]:
        """Returns the template body for a specified stack. You can get the template for running or deleted stacks. For
        deleted stacks, GetTemplate returns the template for up to 90 days after the stack has been deleted. If the
        template doesn't exist, a ValidationError is returned.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=GetTemplate"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionGetTemplateRequest | ActionGetTemplateRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_template_error_mapper,
            request_options=request_options,
        )

    def get_template_summary2(
        self,
        body: ActionGetTemplateSummaryRequest | ActionGetTemplateSummaryRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetTemplateSummary2ErrorBody]:
        """Returns information about a new or existing template. The GetTemplateSummary action is useful for viewing
        parameter information, such as default parameter values and parameter types, before you create or update a stack
        or StackSet. You can use the GetTemplateSummary action when you submit a template, or you can get template
        information for a StackSet, or a running or deleted stack. For deleted stacks, GetTemplateSummary returns the
        template information for up to 90 days after the stack has been deleted. If the template doesn't exist, a
        ValidationError is returned.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=GetTemplateSummary"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionGetTemplateSummaryRequest | ActionGetTemplateSummaryRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_template_summary2_error_mapper,
            request_options=request_options,
        )

    def validate_template(
        self,
        body: ActionValidateTemplateRequest | ActionValidateTemplateRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Validates a specified template. CloudFormation first checks if the template is valid JSON. If it isn't,
        CloudFormation checks if the template is valid YAML. If both these checks fail, CloudFormation returns a
        template validation error.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ValidateTemplate"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionValidateTemplateRequest | ActionValidateTemplateRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncTemplatesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_template(
        self,
        body: ActionGetTemplateRequest | ActionGetTemplateRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetTemplateErrorBody]:
        """Returns the template body for a specified stack. You can get the template for running or deleted stacks. For
        deleted stacks, GetTemplate returns the template for up to 90 days after the stack has been deleted. If the
        template doesn't exist, a ValidationError is returned.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=GetTemplate"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionGetTemplateRequest | ActionGetTemplateRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_template_error_mapper,
            request_options=request_options,
        )

    async def get_template_summary2(
        self,
        body: ActionGetTemplateSummaryRequest | ActionGetTemplateSummaryRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetTemplateSummary2ErrorBody]:
        """Returns information about a new or existing template. The GetTemplateSummary action is useful for viewing
        parameter information, such as default parameter values and parameter types, before you create or update a stack
        or StackSet. You can use the GetTemplateSummary action when you submit a template, or you can get template
        information for a StackSet, or a running or deleted stack. For deleted stacks, GetTemplateSummary returns the
        template information for up to 90 days after the stack has been deleted. If the template doesn't exist, a
        ValidationError is returned.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=GetTemplateSummary"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionGetTemplateSummaryRequest | ActionGetTemplateSummaryRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_template_summary2_error_mapper,
            request_options=request_options,
        )

    async def validate_template(
        self,
        body: ActionValidateTemplateRequest | ActionValidateTemplateRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Validates a specified template. CloudFormation first checks if the template is valid JSON. If it isn't,
        CloudFormation checks if the template is valid YAML. If both these checks fail, CloudFormation returns a
        template validation error.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ValidateTemplate"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionValidateTemplateRequest | ActionValidateTemplateRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )
