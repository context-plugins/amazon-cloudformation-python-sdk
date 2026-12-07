from __future__ import annotations

import os
from collections.abc import Callable, Sequence
from functools import cached_property
from types import TracebackType

from typing_extensions import Self

from .apis.changesets import Changesets
from .apis.generated_template import GeneratedTemplate
from .apis.operations import Operations
from .apis.resource_scan import ResourceScan
from .apis.resources import Resources
from .apis.stack_instance_api import StackInstanceApi
from .apis.stack_refactor import StackRefactor
from .apis.stack_set_api import StackSetApi
from .apis.stack_set_operation_api import StackSetOperationApi
from .apis.stacks import Stacks
from .apis.templates import Templates
from .apis.type_api import TypeApi
from .auth import AuthSchemes
from .base_client import DEFAULT_TIMEOUT, BaseAmazonCloudformationClient
from .core import (
    OPERATING_SYSTEM,
    PYTHON_RUNTIME,
    ApiKeyHeaderScheme,
    HttpClient,
    Httpx2Client,
    LoggingOptionsOrDict,
    RawClient,
    RetryOptionsOrDict,
    SdkHook,
    SdkHooksDict,
    UnconfiguredAuthScheme,
    param,
)


class AmazonCloudformationClient(BaseAmazonCloudformationClient[RawClient]):
    def __init__(
        self,
        *,
        base_url: str | None = None,
        timeout: float = DEFAULT_TIMEOUT,
        retry_options: int | RetryOptionsOrDict | None = None,
        logging_options: LoggingOptionsOrDict | None = None,
        hooks: Sequence[SdkHook] | SdkHooksDict | None = None,
        custom_http_client: HttpClient | None = None,
        sigv4: str | Callable[[], str] | None = None,
    ) -> None:
        super().__init__(
            base_url=base_url, timeout=timeout, retry_options=retry_options, logging_options=logging_options
        )
        self._raw_client = RawClient(
            http_client=custom_http_client if custom_http_client is not None else Httpx2Client(timeout=timeout),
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
        self._auth = AuthSchemes(
            sigv4=ApiKeyHeaderScheme("Authorization", sigv4) if sigv4 is not None else UnconfiguredAuthScheme("sigv4")
        )

    @cached_property
    def changesets(self) -> Changesets:
        return Changesets(self._raw_client, self._server, self._auth)

    @cached_property
    def generated_template(self) -> GeneratedTemplate:
        return GeneratedTemplate(self._raw_client, self._server, self._auth)

    @cached_property
    def operations(self) -> Operations:
        return Operations(self._raw_client, self._server, self._auth)

    @cached_property
    def resource_scan(self) -> ResourceScan:
        return ResourceScan(self._raw_client, self._server, self._auth)

    @cached_property
    def resources(self) -> Resources:
        return Resources(self._raw_client, self._server, self._auth)

    @cached_property
    def stack_instance_api(self) -> StackInstanceApi:
        return StackInstanceApi(self._raw_client, self._server, self._auth)

    @cached_property
    def stack_refactor(self) -> StackRefactor:
        return StackRefactor(self._raw_client, self._server, self._auth)

    @cached_property
    def stack_set_api(self) -> StackSetApi:
        return StackSetApi(self._raw_client, self._server, self._auth)

    @cached_property
    def stack_set_operation_api(self) -> StackSetOperationApi:
        return StackSetOperationApi(self._raw_client, self._server, self._auth)

    @cached_property
    def stacks(self) -> Stacks:
        return Stacks(self._raw_client, self._server, self._auth)

    @cached_property
    def templates(self) -> Templates:
        return Templates(self._raw_client, self._server, self._auth)

    @cached_property
    def type_api(self) -> TypeApi:
        return TypeApi(self._raw_client, self._server, self._auth)

    def close(self) -> None:
        self._raw_client.http_client.close()

    def __enter__(self) -> Self:
        return self

    def __exit__(
        self, exc_type: type[BaseException] | None, exc: BaseException | None, exc_tb: TracebackType | None
    ) -> None:
        self.close()


Client = AmazonCloudformationClient
