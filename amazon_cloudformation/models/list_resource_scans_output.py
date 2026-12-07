from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .resource_scan_summary import ResourceScanSummary, ResourceScanSummaryDict


class ListResourceScansOutput(SdkBaseModel):
    resource_scan_summaries: Optional[list[ResourceScanSummary]] = Field(default=UNSET, alias="ResourceScanSummaries")
    """The list of scans returned."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If the request doesn't return all the remaining results, NextToken is set to a token. To retrieve the next set of
    results, call ListResourceScans again and use that value for the NextToken parameter. If the request returns all
    results, NextToken is set to an empty string."""


class ListResourceScansOutputDict(TypedDict):
    resource_scan_summaries: NotRequired[list[ResourceScanSummaryDict]]
    next_token: NotRequired[str]
