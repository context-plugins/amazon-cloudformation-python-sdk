from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.drift_detection_status import DriftDetectionStatusOrStr
from .enums.drift_status_aws_cloud_formation_stack_set_api import DriftStatusAwsCloudFormationStackSetApiOrStr


class StackSetDriftDetectionDetails(SdkBaseModel):
    drift_status: Optional[DriftStatusAwsCloudFormationStackSetApiOrStr] = Field(default=UNSET, alias="DriftStatus")
    """Status of the StackSet's actual configuration compared to its expected template and parameter configuration.
    DRIFTED: One or more of the stack instances belonging to the StackSet differs from the expected template and
    parameter configuration. A stack instance is considered to have drifted if one or more of the resources in the
    associated stack have drifted. NOT_CHECKED: CloudFormation hasn't checked the StackSet for drift. IN_SYNC: All of
    the stack instances belonging to the StackSet stack match the expected template and parameter configuration."""

    drift_detection_status: Optional[DriftDetectionStatusOrStr] = Field(default=UNSET, alias="DriftDetectionStatus")
    """The status of the StackSet drift detection operation. COMPLETED: The drift detection operation completed without
    failing on any stack instances. FAILED: The drift detection operation exceeded the specified failure tolerance.
    PARTIAL_SUCCESS: The drift detection operation completed without exceeding the failure tolerance for the operation.
    IN_PROGRESS: The drift detection operation is currently being performed. STOPPED: The user has canceled the drift
    detection operation."""

    last_drift_check_timestamp: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastDriftCheckTimestamp")
    """Most recent time when CloudFormation performed a drift detection operation on the StackSet. This value will be
    NULL for any StackSet that drift detection hasn't yet been performed on."""

    total_stack_instances_count: Optional[int] = Field(default=UNSET, alias="TotalStackInstancesCount")
    """The total number of stack instances belonging to this StackSet. The total number of stack instances is equal to
    the total of: Stack instances that match the StackSet configuration. Stack instances that have drifted from the
    StackSet configuration. Stack instances where the drift detection operation has failed. Stack instances currently
    being checked for drift."""

    drifted_stack_instances_count: Optional[int] = Field(default=UNSET, alias="DriftedStackInstancesCount")
    """The number of stack instances that have drifted from the expected template and parameter configuration of the
    StackSet. A stack instance is considered to have drifted if one or more of the resources in the associated stack
    don't match their expected configuration."""

    in_sync_stack_instances_count: Optional[int] = Field(default=UNSET, alias="InSyncStackInstancesCount")
    """The number of stack instances which match the expected template and parameter configuration of the StackSet."""

    in_progress_stack_instances_count: Optional[int] = Field(default=UNSET, alias="InProgressStackInstancesCount")
    """The number of stack instances that are currently being checked for drift."""

    failed_stack_instances_count: Optional[int] = Field(default=UNSET, alias="FailedStackInstancesCount")
    """The number of stack instances for which the drift detection operation failed."""


class StackSetDriftDetectionDetailsDict(TypedDict):
    drift_status: NotRequired[DriftStatusAwsCloudFormationStackSetApiOrStr]
    drift_detection_status: NotRequired[DriftDetectionStatusOrStr]
    last_drift_check_timestamp: NotRequired[RFC3339DateTime]
    total_stack_instances_count: NotRequired[int]
    drifted_stack_instances_count: NotRequired[int]
    in_sync_stack_instances_count: NotRequired[int]
    in_progress_stack_instances_count: NotRequired[int]
    failed_stack_instances_count: NotRequired[int]
