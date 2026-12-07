from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.detection_status import DetectionStatusOrStr
from .enums.stack_drift_status_aws_cloud_formation_operations_api import (
    StackDriftStatusAwsCloudFormationOperationsApiOrStr,
)


class DescribeStackDriftDetectionStatusOutput(SdkBaseModel):
    stack_id: str = Field(alias="StackId")
    """The ID of the stack."""

    stack_drift_detection_id: str = Field(alias="StackDriftDetectionId")
    """The ID of the drift detection results of this operation. CloudFormation generates new results, with a new drift
    detection ID, each time this operation is run. However, the number of reports CloudFormation retains for any given
    stack, and for how long, may vary."""

    stack_drift_status: Optional[StackDriftStatusAwsCloudFormationOperationsApiOrStr] = Field(
        default=UNSET, alias="StackDriftStatus"
    )
    """Status of the stack's actual configuration compared to its expected configuration. DRIFTED: The stack differs
    from its expected template configuration. A stack is considered to have drifted if one or more of its resources have
    drifted. NOT_CHECKED: CloudFormation hasn't checked if the stack differs from its expected template configuration.
    IN_SYNC: The stack's actual configuration matches its expected template configuration. UNKNOWN: CloudFormation could
    not run drift detection for a resource in the stack. See the DetectionStatusReason for details."""

    detection_status: DetectionStatusOrStr = Field(alias="DetectionStatus")
    """The status of the stack drift detection operation. DETECTION_COMPLETE: The stack drift detection operation has
    successfully completed for all resources in the stack that support drift detection. (Resources that don't currently
    support stack detection remain unchecked.) If you specified logical resource IDs for CloudFormation to use as a
    filter for the stack drift detection operation, only the resources with those logical IDs are checked for drift.
    DETECTION_FAILED: The stack drift detection operation has failed for at least one resource in the stack. Results
    will be available for resources on"""

    detection_status_reason: Optional[str] = Field(default=UNSET, alias="DetectionStatusReason")
    """The reason the stack drift detection operation has its current status."""

    drifted_stack_resource_count: Optional[int] = Field(default=UNSET, alias="DriftedStackResourceCount")
    """Total number of stack resources that have drifted. This is NULL until the drift detection operation reaches a
    status of DETECTION_COMPLETE. This value will be 0 for stacks whose drift status is IN_SYNC."""

    timestamp: RFC3339DateTime = Field(alias="Timestamp")
    """Time at which the stack drift detection operation was initiated."""


class DescribeStackDriftDetectionStatusOutputDict(TypedDict):
    stack_id: str
    stack_drift_detection_id: str
    stack_drift_status: NotRequired[StackDriftStatusAwsCloudFormationOperationsApiOrStr]
    detection_status: DetectionStatusOrStr
    detection_status_reason: NotRequired[str]
    drifted_stack_resource_count: NotRequired[int]
    timestamp: RFC3339DateTime
