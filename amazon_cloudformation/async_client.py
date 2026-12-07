from __future__ import annotations

import os
from collections.abc import Awaitable, Callable, Sequence
from functools import cached_property
from types import TracebackType

from typing_extensions import Self

from .apis.changesets import AsyncChangesets
from .apis.generated_template import AsyncGeneratedTemplate
from .apis.operations import AsyncOperations
from .apis.resource_scan import AsyncResourceScan
from .apis.resources import AsyncResources
from .apis.stack_instance_api import AsyncStackInstanceApi
from .apis.stack_refactor import AsyncStackRefactor
from .apis.stack_set_api import AsyncStackSetApi
from .apis.stack_set_operation_api import AsyncStackSetOperationApi
from .apis.stacks import AsyncStacks
from .apis.templates import AsyncTemplates
from .apis.type_api import AsyncTypeApi
from .auth import AsyncAuthSchemes
from .base_client import DEFAULT_TIMEOUT, BaseAmazonCloudformationClient
from .core import (
    OPERATING_SYSTEM,
    PYTHON_RUNTIME,
    AsyncApiKeyHeaderScheme,
    AsyncHttpClient,
    AsyncHttpx2Client,
    AsyncRawClient,
    AsyncSdkHook,
    AsyncSdkHooksDict,
    LoggingOptionsOrDict,
    RetryOptionsOrDict,
    UnconfiguredAuthScheme,
    param,
)


class AsyncAmazonCloudformationClient(BaseAmazonCloudformationClient[AsyncRawClient]):
    def __init__(
        self,
        *,
        base_url: str | None = None,
        timeout: float = DEFAULT_TIMEOUT,
        retry_options: int | RetryOptionsOrDict | None = None,
        logging_options: LoggingOptionsOrDict | None = None,
        hooks: Sequence[AsyncSdkHook] | AsyncSdkHooksDict | None = None,
        custom_async_http_client: AsyncHttpClient | None = None,
        sigv4: str | Callable[[], Awaitable[str]] | None = None,
    ) -> None:
        super().__init__(
            base_url=base_url, timeout=timeout, retry_options=retry_options, logging_options=logging_options
        )
        self._raw_client = AsyncRawClient(
            http_client=(
                custom_async_http_client if custom_async_http_client is not None else AsyncHttpx2Client(timeout=timeout)
            ),
            retry_options=self._retry_options,
            logging_options=self._logging_options,
            hooks=hooks if hooks is not None else [],
            global_headers=[
                param[str]("User-Agent", "AmazonCloudformationClient/0.1.0 Python"),
                param[str]("X-APIMatic-Lang", "Python"),
                param[str]("X-APIMatic-Package-Version", "0.1.0"),
                param[str]("X-APIMatic-Gen-Version", "4.0.0"),
                param[str]("X-APIMatic-OS", OPERATING_SYSTEM),
                param[str]("X-APIMatic-Runtime", PYTHON_RUNTIME),
            ],
        )
        if sigv4 is None:
            sigv4 = os.environ.get("AMAZON_CLOUDFORMATION_SIGV4", "").strip() or None
        self._auth = AsyncAuthSchemes(
            sigv4=(
                AsyncApiKeyHeaderScheme("Authorization", sigv4)
                if sigv4 is not None
                else UnconfiguredAuthScheme("sigv4")
            ),
        )

    @cached_property
    def changesets(self) -> AsyncChangesets:
        return AsyncChangesets(self._raw_client, self._server, self._auth)

    @cached_property
    def generated_template(self) -> AsyncGeneratedTemplate:
        return AsyncGeneratedTemplate(self._raw_client, self._server, self._auth)

    @cached_property
    def operations(self) -> AsyncOperations:
        return AsyncOperations(self._raw_client, self._server, self._auth)

    @cached_property
    def resource_scan(self) -> AsyncResourceScan:
        return AsyncResourceScan(self._raw_client, self._server, self._auth)

    @cached_property
    def resources(self) -> AsyncResources:
        return AsyncResources(self._raw_client, self._server, self._auth)

    @cached_property
    def stack_instance_api(self) -> AsyncStackInstanceApi:
        return AsyncStackInstanceApi(self._raw_client, self._server, self._auth)

    @cached_property
    def stack_refactor(self) -> AsyncStackRefactor:
        return AsyncStackRefactor(self._raw_client, self._server, self._auth)

    @cached_property
    def stack_set_api(self) -> AsyncStackSetApi:
        return AsyncStackSetApi(self._raw_client, self._server, self._auth)

    @cached_property
    def stack_set_operation_api(self) -> AsyncStackSetOperationApi:
        return AsyncStackSetOperationApi(self._raw_client, self._server, self._auth)

    @cached_property
    def stacks(self) -> AsyncStacks:
        return AsyncStacks(self._raw_client, self._server, self._auth)

    @cached_property
    def templates(self) -> AsyncTemplates:
        return AsyncTemplates(self._raw_client, self._server, self._auth)

    @cached_property
    def type_api(self) -> AsyncTypeApi:
        return AsyncTypeApi(self._raw_client, self._server, self._auth)

    async def aclose(self) -> None:
        await self._raw_client.http_client.aclose()

    async def __aenter__(self) -> Self:
        return self

    async def __aexit__(
        self, exc_type: type[BaseException] | None, exc: BaseException | None, exc_tb: TracebackType | None
    ) -> None:
        await self.aclose()


AsyncClient = AsyncAmazonCloudformationClient
