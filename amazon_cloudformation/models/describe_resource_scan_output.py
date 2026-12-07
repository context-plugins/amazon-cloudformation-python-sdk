from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_aws_cloud_formation_resource_scan_api import StatusAwsCloudFormationResourceScanApiOrStr
from .scan_filter import ScanFilter, ScanFilterDict


class DescribeResourceScanOutput(SdkBaseModel):
    resource_scan_id: Optional[str] = Field(default=UNSET, alias="ResourceScanId")
    """The Amazon Resource Name (ARN) of the resource scan. The format is
    arn:${Partition}:cloudformation:${Region}:${Account}:resourceScan/${Id}. An example is
    arn:aws:cloudformation:us-east-1:123456789012:resourceScan/f5b490f7-7ed4-428a-aa06-31ff25db0772 ."""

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

    resource_types: Optional[list[str]] = Field(default=UNSET, alias="ResourceTypes")
    """The list of resource types for the specified scan. Resource types are only available for scans with a Status set
    to COMPLETE or FAILED ."""

    resources_scanned: Optional[int] = Field(default=UNSET, alias="ResourcesScanned")
    """The number of resources that were listed. This is only available for scans with a Status set to COMPLETE,
    EXPIRED, or FAILED ."""

    resources_read: Optional[int] = Field(default=UNSET, alias="ResourcesRead")
    """The number of resources that were read. This is only available for scans with a Status set to COMPLETE, EXPIRED,
    or FAILED. This field may be 0 if the resource scan failed with a ResourceScanLimitExceededException."""

    scan_filters: Optional[list[ScanFilter]] = Field(default=UNSET, alias="ScanFilters")
    """The scan filters that were used."""


class DescribeResourceScanOutputDict(TypedDict):
    resource_scan_id: NotRequired[str]
    status: NotRequired[StatusAwsCloudFormationResourceScanApiOrStr]
    status_reason: NotRequired[str]
    start_time: NotRequired[RFC3339DateTime]
    end_time: NotRequired[RFC3339DateTime]
    percentage_completed: NotRequired[float]
    resource_types: NotRequired[list[str]]
    resources_scanned: NotRequired[int]
    resources_read: NotRequired[int]
    scan_filters: NotRequired[list[ScanFilterDict]]
