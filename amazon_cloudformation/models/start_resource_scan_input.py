from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .scan_filter import ScanFilter, ScanFilterDict


class StartResourceScanInput(SdkBaseModel):
    client_request_token: Optional[str] = Field(default=UNSET, alias="ClientRequestToken")
    """A unique identifier for this StartResourceScan request. Specify this token if you plan to retry requests so that
    CloudFormation knows that you're not attempting to start a new resource scan."""

    scan_filters: Optional[list[ScanFilter]] = Field(default=UNSET, alias="ScanFilters")
    """The scan filters to use."""


class StartResourceScanInputDict(TypedDict):
    client_request_token: NotRequired[str]
    scan_filters: NotRequired[list[ScanFilterDict]]
