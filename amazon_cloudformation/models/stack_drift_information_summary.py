from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.stack_drift_status_aws_cloud_formation_stacks_api import StackDriftStatusAwsCloudFormationStacksApiOrStr


class StackDriftInformationSummary(SdkBaseModel):
    stack_drift_status: StackDriftStatusAwsCloudFormationStacksApiOrStr = Field(alias="StackDriftStatus")
    """Status of the stack's actual configuration compared to its expected template configuration. DRIFTED: The stack
    differs from its expected template configuration. A stack is considered to have drifted if one or more of its
    resources have drifted. NOT_CHECKED: CloudFormation hasn't checked if the stack differs from its expected template
    configuration. IN_SYNC: The stack's actual configuration matches its expected template configuration. UNKNOWN:
    CloudFormation could not run drift detection for a resource in the stack."""

    last_check_timestamp: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastCheckTimestamp")
    """Most recent time when a drift detection operation was initiated on the stack, or any of its individual resources
    that support drift detection."""


class StackDriftInformationSummaryDict(TypedDict):
    stack_drift_status: StackDriftStatusAwsCloudFormationStacksApiOrStr
    last_check_timestamp: NotRequired[RFC3339DateTime]
