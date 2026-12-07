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
from ..errors.describe_resource_scan_error import DescribeResourceScanErrorBody, describe_resource_scan_error_mapper
from ..errors.start_resource_scan_error import StartResourceScanErrorBody, start_resource_scan_error_mapper
from ..models.action_describe_resource_scan_request import (
    ActionDescribeResourceScanRequest,
    ActionDescribeResourceScanRequestDict,
)
from ..models.action_list_resource_scans_request import (
    ActionListResourceScansRequest,
    ActionListResourceScansRequestDict,
)
from ..models.action_start_resource_scan_request import (
    ActionStartResourceScanRequest,
    ActionStartResourceScanRequestDict,
)
from ..server.server import Server


class ResourceScan:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ResourceScanWithRawResponse(client, server, auth)

    def describe_resource_scan(
        self,
        body: ActionDescribeResourceScanRequest | ActionDescribeResourceScanRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Describes details of a resource scan.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceScanNotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_resource_scan(body, request_options=request_options))

    def list_resource_scans(
        self,
        body: ActionListResourceScansRequest | ActionListResourceScansRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """List the resource scans from newest to oldest. By default it will return up to 10 resource scans.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_resource_scans(body, request_options=request_options))

    def start_resource_scan(
        self,
        body: ActionStartResourceScanRequest | ActionStartResourceScanRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Starts a scan of the resources in this account in this Region. You can the status of a scan using the
        ListResourceScans API action.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceScanInProgressException; ResourceScanLimitExceededException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.start_resource_scan(body, request_options=request_options))

    @property
    def with_raw_response(self) -> ResourceScanWithRawResponse:
        return self._with_raw_response


class AsyncResourceScan:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncResourceScanWithRawResponse(client, server, auth)

    async def describe_resource_scan(
        self,
        body: ActionDescribeResourceScanRequest | ActionDescribeResourceScanRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Describes details of a resource scan.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceScanNotFoundException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_resource_scan(body, request_options=request_options))

    async def list_resource_scans(
        self,
        body: ActionListResourceScansRequest | ActionListResourceScansRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """List the resource scans from newest to oldest. By default it will return up to 10 resource scans.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.list_resource_scans(body, request_options=request_options))

    async def start_resource_scan(
        self,
        body: ActionStartResourceScanRequest | ActionStartResourceScanRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Starts a scan of the resources in this account in this Region. You can the status of a scan using the
        ListResourceScans API action.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceScanInProgressException; ResourceScanLimitExceededException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.start_resource_scan(body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncResourceScanWithRawResponse:
        return self._with_raw_response


class ResourceScanWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def describe_resource_scan(
        self,
        body: ActionDescribeResourceScanRequest | ActionDescribeResourceScanRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeResourceScanErrorBody]:
        """Describes details of a resource scan.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeResourceScan"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeResourceScanRequest | ActionDescribeResourceScanRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_resource_scan_error_mapper,
            request_options=request_options,
        )

    def list_resource_scans(
        self,
        body: ActionListResourceScansRequest | ActionListResourceScansRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """List the resource scans from newest to oldest. By default it will return up to 10 resource scans.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ListResourceScans"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionListResourceScansRequest | ActionListResourceScansRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def start_resource_scan(
        self,
        body: ActionStartResourceScanRequest | ActionStartResourceScanRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, StartResourceScanErrorBody]:
        """Starts a scan of the resources in this account in this Region. You can the status of a scan using the
        ListResourceScans API action.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=StartResourceScan"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionStartResourceScanRequest | ActionStartResourceScanRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=start_resource_scan_error_mapper,
            request_options=request_options,
        )


class AsyncResourceScanWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def describe_resource_scan(
        self,
        body: ActionDescribeResourceScanRequest | ActionDescribeResourceScanRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeResourceScanErrorBody]:
        """Describes details of a resource scan.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeResourceScan"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeResourceScanRequest | ActionDescribeResourceScanRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_resource_scan_error_mapper,
            request_options=request_options,
        )

    async def list_resource_scans(
        self,
        body: ActionListResourceScansRequest | ActionListResourceScansRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """List the resource scans from newest to oldest. By default it will return up to 10 resource scans.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ListResourceScans"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionListResourceScansRequest | ActionListResourceScansRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def start_resource_scan(
        self,
        body: ActionStartResourceScanRequest | ActionStartResourceScanRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, StartResourceScanErrorBody]:
        """Starts a scan of the resources in this account in this Region. You can the status of a scan using the
        ListResourceScans API action.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=StartResourceScan"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionStartResourceScanRequest | ActionStartResourceScanRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=start_resource_scan_error_mapper,
            request_options=request_options,
        )
