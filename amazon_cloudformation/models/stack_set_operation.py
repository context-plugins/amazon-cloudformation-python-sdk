from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .deployment_targets import DeploymentTargets, DeploymentTargetsDict
from .enums.action_aws_cloud_formation_stack_set_operation_api import ActionAwsCloudFormationStackSetOperationApiOrStr
from .enums.status_aws_cloud_formation_stack_set_operation_api import StatusAwsCloudFormationStackSetOperationApiOrStr
from .stack_set_drift_detection_details import StackSetDriftDetectionDetails, StackSetDriftDetectionDetailsDict
from .stack_set_operation_preferences import StackSetOperationPreferences, StackSetOperationPreferencesDict
from .stack_set_operation_status_details import StackSetOperationStatusDetails, StackSetOperationStatusDetailsDict


class StackSetOperation(SdkBaseModel):
    operation_id: Optional[str] = Field(default=UNSET, alias="OperationId")
    """The unique ID of a StackSet operation."""

    stack_set_id: Optional[str] = Field(default=UNSET, alias="StackSetId")
    """The ID of the StackSet."""

    action: Optional[ActionAwsCloudFormationStackSetOperationApiOrStr] = Field(default=UNSET, alias="Action")
    """The type of StackSet operation: CREATE, UPDATE, or DELETE. Create and delete operations affect only the specified
    stack instances that are associated with the specified StackSet. Update operations affect both the StackSet itself,
    in addition to all associated stack instances."""

    status: Optional[StatusAwsCloudFormationStackSetOperationApiOrStr] = Field(default=UNSET, alias="Status")
    """The status of the operation. FAILED: The operation exceeded the specified failure tolerance. The failure
    tolerance value that you've set for an operation is applied for each Region during stack create and update
    operations. If the number of failed stacks within a Region exceeds the failure tolerance, the status of the
    operation in the Region is set to FAILED. This in turn sets the status of the operation as a whole to FAILED, and
    CloudFormation cancels the operation in any remaining Regions. QUEUED: [Service-managed permissions] For automatic
    deployments that require a sequence of operations,"""

    operation_preferences: Optional[StackSetOperationPreferences] = Field(default=UNSET, alias="OperationPreferences")
    retain_stacks: Optional[bool] = Field(default=UNSET, alias="RetainStacks")
    """For StackSet operations of action type DELETE, specifies whether to remove the stack instances from the specified
    StackSet, but doesn't delete the stacks. You can't re-associate a retained stack, or add an existing, saved stack to
    a new StackSet."""

    administration_role_arn: Optional[str] = Field(default=UNSET, alias="AdministrationRoleARN")
    """The Amazon Resource Name (ARN) of the IAM role used to perform this StackSet operation. Use customized
    administrator roles to control which users or groups can manage specific StackSets within the same administrator
    account. For more information, see Grant self-managed permissions in the CloudFormation User Guide."""

    execution_role_name: Optional[str] = Field(default=UNSET, alias="ExecutionRoleName")
    """The name of the IAM execution role used to create or update the StackSet. Use customized execution roles to
    control which stack resources users and groups can include in their StackSets."""

    creation_timestamp: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreationTimestamp")
    """The time at which the operation was initiated. Note that the creation times for the stack set operation might
    differ from the creation time of the individual stacks themselves. This is because CloudFormation needs to perform
    preparatory work for the operation, such as dispatching the work to the requested Regions, before actually creating
    the first stacks."""

    end_timestamp: Optional[RFC3339DateTime] = Field(default=UNSET, alias="EndTimestamp")
    """The time at which the StackSet operation ended, across all accounts and Regions specified. Note that this doesn't
    necessarily mean that the StackSet operation was successful, or even attempted, in each account or Region."""

    deployment_targets: Optional[DeploymentTargets] = Field(default=UNSET, alias="DeploymentTargets")
    stack_set_drift_detection_details: Optional[StackSetDriftDetectionDetails] = Field(
        default=UNSET, alias="StackSetDriftDetectionDetails"
    )
    status_reason: Optional[str] = Field(default=UNSET, alias="StatusReason")
    """The status of the operation in details."""

    status_details: Optional[StackSetOperationStatusDetails] = Field(default=UNSET, alias="StatusDetails")


class StackSetOperationDict(TypedDict):
    operation_id: NotRequired[str]
    stack_set_id: NotRequired[str]
    action: NotRequired[ActionAwsCloudFormationStackSetOperationApiOrStr]
    status: NotRequired[StatusAwsCloudFormationStackSetOperationApiOrStr]
    operation_preferences: NotRequired[StackSetOperationPreferencesDict]
    retain_stacks: NotRequired[bool]
    administration_role_arn: NotRequired[str]
    execution_role_name: NotRequired[str]
    creation_timestamp: NotRequired[RFC3339DateTime]
    end_timestamp: NotRequired[RFC3339DateTime]
    deployment_targets: NotRequired[DeploymentTargetsDict]
    stack_set_drift_detection_details: NotRequired[StackSetDriftDetectionDetailsDict]
    status_reason: NotRequired[str]
    status_details: NotRequired[StackSetOperationStatusDetailsDict]
