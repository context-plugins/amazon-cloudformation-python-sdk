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
from ..errors.deregister_type_error import DeregisterTypeErrorBody, deregister_type_error_mapper
from ..errors.describe_type_error import DescribeTypeErrorBody, describe_type_error_mapper
from ..errors.list_types_error import ListTypesErrorBody, list_types_error_mapper
from ..errors.register_type_error import RegisterTypeErrorBody, register_type_error_mapper
from ..errors.test_type_error import TestTypeErrorBody, test_type_error_mapper
from ..models.action_deregister_type_request import ActionDeregisterTypeRequest, ActionDeregisterTypeRequestDict
from ..models.action_describe_type_request import ActionDescribeTypeRequest, ActionDescribeTypeRequestDict
from ..models.action_list_types_request import ActionListTypesRequest, ActionListTypesRequestDict
from ..models.action_register_type_request import ActionRegisterTypeRequest, ActionRegisterTypeRequestDict
from ..models.action_test_type_request import ActionTestTypeRequest, ActionTestTypeRequestDict
from ..server.server import Server


class TypeApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = TypeApiWithRawResponse(client, server, auth)

    def deregister_type(
        self,
        body: ActionDeregisterTypeRequest | ActionDeregisterTypeRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Marks an extension or extension version as DEPRECATED in the CloudFormation registry, removing it from active
        use. Deprecated extensions or extension versions cannot be used in CloudFormation operations. To deregister an
        entire extension, you must individually deregister all active versions of that extension. If an extension has
        only a single active version, deregistering that version results in the extension itself being deregistered and
        marked as deprecated in the registry. You can't deregister the default version of an extension if there are
        other active version of that extension. If you do deregister the default version of an extension, the extension
        type itself is deregistered as well and marked as deprecated. To view the deprecation status of an extension or
        extension version, use DescribeType. For more information, see Remove third-party private extensions from your
        account in the CloudFormation User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CFNRegistryException TypeNotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.deregister_type(body, request_options=request_options))

    def describe_type(
        self,
        body: ActionDescribeTypeRequest | ActionDescribeTypeRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns detailed information about an extension from the CloudFormation registry in your current account and
        Region. If you specify a VersionId, DescribeType returns information about that specific extension version.
        Otherwise, it returns information about the default extension version. For more information, see Edit
        configuration data for extensions in your account in the CloudFormation User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CFNRegistryException TypeNotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_type(body, request_options=request_options))

    def list_types(
        self,
        body: ActionListTypesRequest | ActionListTypesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns summary information about all extensions, including your private resource types, modules, and Hooks
        as well as all public extensions from Amazon Web Services and third-party publishers.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CFNRegistryException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_types(body, request_options=request_options))

    def register_type(
        self,
        body: ActionRegisterTypeRequest | ActionRegisterTypeRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Registers an extension with the CloudFormation service. Registering an extension makes it available for use
        in CloudFormation templates in your Amazon Web Services account, and includes: Validating the extension schema.
        Determining which handlers, if any, have been specified for the extension. Making the extension available for
        use in your account. For more information about how to develop extensions and ready them for registration, see
        Creating resource types using the CloudFormation CLI in the CloudFormation Command Line Interface (CLI) User
        Guide. You can have a maximum of 50 resource extension versions registered at a time. This maximum is per
        account and per Region. Use DeregisterType to deregister specific extension versions if necessary. Once you have
        initiated a registration request using RegisterType, you can use DescribeTypeRegistration to monitor the
        progress of the registration request. Once you have registered a private extension in your account and Region,
        use SetTypeConfiguration to specify configuration properties for the extension. For more information, see Edit
        configuration data for extensions in your account in the CloudFormation User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CFNRegistryException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.register_type(body, request_options=request_options))

    def test_type(
        self,
        body: ActionTestTypeRequest | ActionTestTypeRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Tests a registered extension to make sure it meets all necessary requirements for being published in the
        CloudFormation registry. For resource types, this includes passing all contracts tests defined for the type. For
        modules, this includes determining if the module's model meets all necessary requirements. For more information,
        see Testing your public extension before publishing in the CloudFormation Command Line Interface (CLI) User
        Guide. If you don't specify a version, CloudFormation uses the default version of the extension in your account
        and Region for testing. To perform testing, CloudFormation assumes the execution role specified when the type
        was registered. For more information, see RegisterType. Once you've initiated testing on an extension using
        TestType, you can pass the returned TypeVersionArn into DescribeType to monitor the current test status and test
        status description for the extension. An extension must have a test status of PASSED before it can be published.
        For more information, see Publishing extensions to make them available for public use in the CloudFormation
        Command Line Interface (CLI) User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CFNRegistryException TypeNotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.test_type(body, request_options=request_options))

    @property
    def with_raw_response(self) -> TypeApiWithRawResponse:
        return self._with_raw_response


class AsyncTypeApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncTypeApiWithRawResponse(client, server, auth)

    async def deregister_type(
        self,
        body: ActionDeregisterTypeRequest | ActionDeregisterTypeRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Marks an extension or extension version as DEPRECATED in the CloudFormation registry, removing it from active
        use. Deprecated extensions or extension versions cannot be used in CloudFormation operations. To deregister an
        entire extension, you must individually deregister all active versions of that extension. If an extension has
        only a single active version, deregistering that version results in the extension itself being deregistered and
        marked as deprecated in the registry. You can't deregister the default version of an extension if there are
        other active version of that extension. If you do deregister the default version of an extension, the extension
        type itself is deregistered as well and marked as deprecated. To view the deprecation status of an extension or
        extension version, use DescribeType. For more information, see Remove third-party private extensions from your
        account in the CloudFormation User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CFNRegistryException TypeNotFoundException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.deregister_type(body, request_options=request_options))

    async def describe_type(
        self,
        body: ActionDescribeTypeRequest | ActionDescribeTypeRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns detailed information about an extension from the CloudFormation registry in your current account and
        Region. If you specify a VersionId, DescribeType returns information about that specific extension version.
        Otherwise, it returns information about the default extension version. For more information, see Edit
        configuration data for extensions in your account in the CloudFormation User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CFNRegistryException TypeNotFoundException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_type(body, request_options=request_options))

    async def list_types(
        self,
        body: ActionListTypesRequest | ActionListTypesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns summary information about all extensions, including your private resource types, modules, and Hooks
        as well as all public extensions from Amazon Web Services and third-party publishers.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CFNRegistryException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.list_types(body, request_options=request_options))

    async def register_type(
        self,
        body: ActionRegisterTypeRequest | ActionRegisterTypeRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Registers an extension with the CloudFormation service. Registering an extension makes it available for use
        in CloudFormation templates in your Amazon Web Services account, and includes: Validating the extension schema.
        Determining which handlers, if any, have been specified for the extension. Making the extension available for
        use in your account. For more information about how to develop extensions and ready them for registration, see
        Creating resource types using the CloudFormation CLI in the CloudFormation Command Line Interface (CLI) User
        Guide. You can have a maximum of 50 resource extension versions registered at a time. This maximum is per
        account and per Region. Use DeregisterType to deregister specific extension versions if necessary. Once you have
        initiated a registration request using RegisterType, you can use DescribeTypeRegistration to monitor the
        progress of the registration request. Once you have registered a private extension in your account and Region,
        use SetTypeConfiguration to specify configuration properties for the extension. For more information, see Edit
        configuration data for extensions in your account in the CloudFormation User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CFNRegistryException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.register_type(body, request_options=request_options))

    async def test_type(
        self,
        body: ActionTestTypeRequest | ActionTestTypeRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Tests a registered extension to make sure it meets all necessary requirements for being published in the
        CloudFormation registry. For resource types, this includes passing all contracts tests defined for the type. For
        modules, this includes determining if the module's model meets all necessary requirements. For more information,
        see Testing your public extension before publishing in the CloudFormation Command Line Interface (CLI) User
        Guide. If you don't specify a version, CloudFormation uses the default version of the extension in your account
        and Region for testing. To perform testing, CloudFormation assumes the execution role specified when the type
        was registered. For more information, see RegisterType. Once you've initiated testing on an extension using
        TestType, you can pass the returned TypeVersionArn into DescribeType to monitor the current test status and test
        status description for the extension. An extension must have a test status of PASSED before it can be published.
        For more information, see Publishing extensions to make them available for public use in the CloudFormation
        Command Line Interface (CLI) User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CFNRegistryException TypeNotFoundException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.test_type(body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncTypeApiWithRawResponse:
        return self._with_raw_response


class TypeApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def deregister_type(
        self,
        body: ActionDeregisterTypeRequest | ActionDeregisterTypeRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeregisterTypeErrorBody]:
        """Marks an extension or extension version as DEPRECATED in the CloudFormation registry, removing it from active
        use. Deprecated extensions or extension versions cannot be used in CloudFormation operations. To deregister an
        entire extension, you must individually deregister all active versions of that extension. If an extension has
        only a single active version, deregistering that version results in the extension itself being deregistered and
        marked as deprecated in the registry. You can't deregister the default version of an extension if there are
        other active version of that extension. If you do deregister the default version of an extension, the extension
        type itself is deregistered as well and marked as deprecated. To view the deprecation status of an extension or
        extension version, use DescribeType. For more information, see Remove third-party private extensions from your
        account in the CloudFormation User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeregisterType"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDeregisterTypeRequest | ActionDeregisterTypeRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=deregister_type_error_mapper,
            request_options=request_options,
        )

    def describe_type(
        self,
        body: ActionDescribeTypeRequest | ActionDescribeTypeRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeTypeErrorBody]:
        """Returns detailed information about an extension from the CloudFormation registry in your current account and
        Region. If you specify a VersionId, DescribeType returns information about that specific extension version.
        Otherwise, it returns information about the default extension version. For more information, see Edit
        configuration data for extensions in your account in the CloudFormation User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeType"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDescribeTypeRequest | ActionDescribeTypeRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_type_error_mapper,
            request_options=request_options,
        )

    def list_types(
        self,
        body: ActionListTypesRequest | ActionListTypesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListTypesErrorBody]:
        """Returns summary information about all extensions, including your private resource types, modules, and Hooks
        as well as all public extensions from Amazon Web Services and third-party publishers.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ListTypes"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionListTypesRequest | ActionListTypesRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_types_error_mapper,
            request_options=request_options,
        )

    def register_type(
        self,
        body: ActionRegisterTypeRequest | ActionRegisterTypeRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RegisterTypeErrorBody]:
        """Registers an extension with the CloudFormation service. Registering an extension makes it available for use
        in CloudFormation templates in your Amazon Web Services account, and includes: Validating the extension schema.
        Determining which handlers, if any, have been specified for the extension. Making the extension available for
        use in your account. For more information about how to develop extensions and ready them for registration, see
        Creating resource types using the CloudFormation CLI in the CloudFormation Command Line Interface (CLI) User
        Guide. You can have a maximum of 50 resource extension versions registered at a time. This maximum is per
        account and per Region. Use DeregisterType to deregister specific extension versions if necessary. Once you have
        initiated a registration request using RegisterType, you can use DescribeTypeRegistration to monitor the
        progress of the registration request. Once you have registered a private extension in your account and Region,
        use SetTypeConfiguration to specify configuration properties for the extension. For more information, see Edit
        configuration data for extensions in your account in the CloudFormation User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=RegisterType"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionRegisterTypeRequest | ActionRegisterTypeRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=register_type_error_mapper,
            request_options=request_options,
        )

    def test_type(
        self,
        body: ActionTestTypeRequest | ActionTestTypeRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, TestTypeErrorBody]:
        """Tests a registered extension to make sure it meets all necessary requirements for being published in the
        CloudFormation registry. For resource types, this includes passing all contracts tests defined for the type. For
        modules, this includes determining if the module's model meets all necessary requirements. For more information,
        see Testing your public extension before publishing in the CloudFormation Command Line Interface (CLI) User
        Guide. If you don't specify a version, CloudFormation uses the default version of the extension in your account
        and Region for testing. To perform testing, CloudFormation assumes the execution role specified when the type
        was registered. For more information, see RegisterType. Once you've initiated testing on an extension using
        TestType, you can pass the returned TypeVersionArn into DescribeType to monitor the current test status and test
        status description for the extension. An extension must have a test status of PASSED before it can be published.
        For more information, see Publishing extensions to make them available for public use in the CloudFormation
        Command Line Interface (CLI) User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=TestType"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionTestTypeRequest | ActionTestTypeRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=test_type_error_mapper,
            request_options=request_options,
        )


class AsyncTypeApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def deregister_type(
        self,
        body: ActionDeregisterTypeRequest | ActionDeregisterTypeRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeregisterTypeErrorBody]:
        """Marks an extension or extension version as DEPRECATED in the CloudFormation registry, removing it from active
        use. Deprecated extensions or extension versions cannot be used in CloudFormation operations. To deregister an
        entire extension, you must individually deregister all active versions of that extension. If an extension has
        only a single active version, deregistering that version results in the extension itself being deregistered and
        marked as deprecated in the registry. You can't deregister the default version of an extension if there are
        other active version of that extension. If you do deregister the default version of an extension, the extension
        type itself is deregistered as well and marked as deprecated. To view the deprecation status of an extension or
        extension version, use DescribeType. For more information, see Remove third-party private extensions from your
        account in the CloudFormation User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeregisterType"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDeregisterTypeRequest | ActionDeregisterTypeRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=deregister_type_error_mapper,
            request_options=request_options,
        )

    async def describe_type(
        self,
        body: ActionDescribeTypeRequest | ActionDescribeTypeRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeTypeErrorBody]:
        """Returns detailed information about an extension from the CloudFormation registry in your current account and
        Region. If you specify a VersionId, DescribeType returns information about that specific extension version.
        Otherwise, it returns information about the default extension version. For more information, see Edit
        configuration data for extensions in your account in the CloudFormation User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeType"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDescribeTypeRequest | ActionDescribeTypeRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_type_error_mapper,
            request_options=request_options,
        )

    async def list_types(
        self,
        body: ActionListTypesRequest | ActionListTypesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListTypesErrorBody]:
        """Returns summary information about all extensions, including your private resource types, modules, and Hooks
        as well as all public extensions from Amazon Web Services and third-party publishers.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ListTypes"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionListTypesRequest | ActionListTypesRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_types_error_mapper,
            request_options=request_options,
        )

    async def register_type(
        self,
        body: ActionRegisterTypeRequest | ActionRegisterTypeRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RegisterTypeErrorBody]:
        """Registers an extension with the CloudFormation service. Registering an extension makes it available for use
        in CloudFormation templates in your Amazon Web Services account, and includes: Validating the extension schema.
        Determining which handlers, if any, have been specified for the extension. Making the extension available for
        use in your account. For more information about how to develop extensions and ready them for registration, see
        Creating resource types using the CloudFormation CLI in the CloudFormation Command Line Interface (CLI) User
        Guide. You can have a maximum of 50 resource extension versions registered at a time. This maximum is per
        account and per Region. Use DeregisterType to deregister specific extension versions if necessary. Once you have
        initiated a registration request using RegisterType, you can use DescribeTypeRegistration to monitor the
        progress of the registration request. Once you have registered a private extension in your account and Region,
        use SetTypeConfiguration to specify configuration properties for the extension. For more information, see Edit
        configuration data for extensions in your account in the CloudFormation User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=RegisterType"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionRegisterTypeRequest | ActionRegisterTypeRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=register_type_error_mapper,
            request_options=request_options,
        )

    async def test_type(
        self,
        body: ActionTestTypeRequest | ActionTestTypeRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, TestTypeErrorBody]:
        """Tests a registered extension to make sure it meets all necessary requirements for being published in the
        CloudFormation registry. For resource types, this includes passing all contracts tests defined for the type. For
        modules, this includes determining if the module's model meets all necessary requirements. For more information,
        see Testing your public extension before publishing in the CloudFormation Command Line Interface (CLI) User
        Guide. If you don't specify a version, CloudFormation uses the default version of the extension in your account
        and Region for testing. To perform testing, CloudFormation assumes the execution role specified when the type
        was registered. For more information, see RegisterType. Once you've initiated testing on an extension using
        TestType, you can pass the returned TypeVersionArn into DescribeType to monitor the current test status and test
        status description for the extension. An extension must have a test status of PASSED before it can be published.
        For more information, see Publishing extensions to make them available for public use in the CloudFormation
        Command Line Interface (CLI) User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=TestType"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionTestTypeRequest | ActionTestTypeRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=test_type_error_mapper,
            request_options=request_options,
        )
