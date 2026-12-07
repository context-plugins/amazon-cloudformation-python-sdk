from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.stack_resource_drift_status_filter import StackResourceDriftStatusFilterOrStr


class ActionDescribeStackResourceDriftsRequest(SdkBaseModel):
    action: Literal["DescribeStackResourceDrifts"] = Field(default="DescribeStackResourceDrifts", alias="Action")
    version: Literal["2010-05-15"] = Field(default="2010-05-15", alias="Version")
    stack_name: str = Field(alias="StackName")
    """The name of the stack for which you want drift information."""

    stack_resource_drift_status_filters: Optional[list[StackResourceDriftStatusFilterOrStr]] = Field(
        default=UNSET, alias="StackResourceDriftStatusFilters"
    )
    """The resource drift status values to use as filters for the resource drift results returned. DELETED: The resource
    differs from its expected template configuration in that the resource has been deleted. MODIFIED: One or more
    resource properties differ from their expected template values. IN_SYNC: The resource's actual configuration matches
    its expected template configuration. NOT_CHECKED: CloudFormation doesn't currently return this value. UNKNOWN:
    CloudFormation could not run drift detection for the resource."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token for the next set of items to return. (You received this token from a previous call.)"""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of results to be returned with a single call. If the number of available results exceeds this
    maximum, the response includes a NextToken value that you can assign to the NextToken request parameter to get the
    next set of results."""


class ActionDescribeStackResourceDriftsRequestDict(TypedDict):
    action: Literal["DescribeStackResourceDrifts"]
    version: Literal["2010-05-15"]
    stack_name: str
    stack_resource_drift_status_filters: NotRequired[list[StackResourceDriftStatusFilterOrStr]]
    next_token: NotRequired[str]
    max_results: NotRequired[int]
