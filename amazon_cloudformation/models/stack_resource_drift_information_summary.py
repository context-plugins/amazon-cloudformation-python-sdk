from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.stack_resource_drift_status_stack_resource_drift_information_summary import (
    StackResourceDriftStatusStackResourceDriftInformationSummaryOrStr,
)


class StackResourceDriftInformationSummary(SdkBaseModel):
    stack_resource_drift_status: StackResourceDriftStatusStackResourceDriftInformationSummaryOrStr = Field(
        alias="StackResourceDriftStatus"
    )
    """Status of the resource's actual configuration compared to its expected configuration. DELETED: The resource
    differs from its expected configuration in that it has been deleted. MODIFIED: The resource differs from its
    expected configuration. NOT_CHECKED: CloudFormation hasn't checked if the resource differs from its expected
    configuration. Any resources that don't currently support drift detection have a status of NOT_CHECKED. For more
    information, see Resource type support for imports and drift detection. If you performed a ContinueUpdateRollback
    operation on a stack, resources skipped using R"""

    last_check_timestamp: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastCheckTimestamp")
    """When CloudFormation last checked if the resource had drifted from its expected configuration."""


class StackResourceDriftInformationSummaryDict(TypedDict):
    stack_resource_drift_status: StackResourceDriftStatusStackResourceDriftInformationSummaryOrStr
    last_check_timestamp: NotRequired[RFC3339DateTime]
