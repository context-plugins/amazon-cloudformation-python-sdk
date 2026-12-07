from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.scan_type import ScanTypeOrStr
from .enums.status_aws_cloud_formation_resource_scan_api import StatusAwsCloudFormationResourceScanApiOrStr


class ResourceScanSummary(SdkBaseModel):
    resource_scan_id: Optional[str] = Field(default=UNSET, alias="ResourceScanId")
    """The Amazon Resource Name (ARN) of the resource scan."""

    status: Optional[StatusAwsCloudFormationResourceScanApiOrStr] = Field(default=UNSET, alias="Status")
    """Status of the resource scan. IN_PROGRESS The resource scan is still in progress. COMPLETE The resource scan is
    complete. EXPIRED The resource scan has expired. FAILED The resource scan has failed."""

    status_reason: Optional[str] = Field(default=UNSET, alias="StatusReason")
    """The reason for the resource scan status, providing more information if a failure happened."""

    start_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="StartTime")
    """The time that the resource scan was started."""

    end_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="EndTime")
    """The time that the resource scan was finished."""

    percentage_completed: Optional[float] = Field(default=UNSET, alias="PercentageCompleted")
    """The percentage of the resource scan that has been completed."""

    scan_type: Optional[ScanTypeOrStr] = Field(default=UNSET, alias="ScanType")
    """The scan type that has been completed."""


class ResourceScanSummaryDict(TypedDict):
    resource_scan_id: NotRequired[str]
    status: NotRequired[StatusAwsCloudFormationResourceScanApiOrStr]
    status_reason: NotRequired[str]
    start_time: NotRequired[RFC3339DateTime]
    end_time: NotRequired[RFC3339DateTime]
    percentage_completed: NotRequired[float]
    scan_type: NotRequired[ScanTypeOrStr]
