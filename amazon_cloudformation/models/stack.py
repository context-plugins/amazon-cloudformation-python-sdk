from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .deployment_config import DeploymentConfig, DeploymentConfigDict
from .enums.capability import CapabilityOrStr
from .enums.deletion_mode import DeletionModeOrStr
from .enums.detailed_status_aws_cloud_formation_stacks_api import DetailedStatusAwsCloudFormationStacksApiOrStr
from .enums.stack_status import StackStatusOrStr
from .operation_entry import OperationEntry, OperationEntryDict
from .output import Output, OutputDict
from .parameter import Parameter, ParameterDict
from .rollback_configuration import RollbackConfiguration, RollbackConfigurationDict
from .stack_drift_information import StackDriftInformation, StackDriftInformationDict
from .tag_model import TagModel, TagModelDict


class Stack(SdkBaseModel):
    stack_id: Optional[str] = Field(default=UNSET, alias="StackId")
    """Unique identifier of the stack."""

    stack_name: str = Field(alias="StackName")
    """The name associated with the stack."""

    change_set_id: Optional[str] = Field(default=UNSET, alias="ChangeSetId")
    """The unique ID of the change set."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A user-defined description associated with the stack."""

    parameters: Optional[list[Parameter]] = Field(default=UNSET, alias="Parameters")
    """A list of Parameter structures."""

    creation_time: RFC3339DateTime = Field(alias="CreationTime")
    """The time at which the stack was created."""

    deletion_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="DeletionTime")
    """The time the stack was deleted."""

    last_updated_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastUpdatedTime")
    """The time the stack was last updated. This field will only be returned if the stack has been updated at least
    once."""

    rollback_configuration: Optional[RollbackConfiguration] = Field(default=UNSET, alias="RollbackConfiguration")
    stack_status: StackStatusOrStr = Field(alias="StackStatus")
    """Current status of the stack."""

    stack_status_reason: Optional[str] = Field(default=UNSET, alias="StackStatusReason")
    """Success/failure message associated with the stack status."""

    disable_rollback: Optional[bool] = Field(default=UNSET, alias="DisableRollback")
    """Boolean to enable or disable rollback on stack creation failures: true: disable rollback. false: enable
    rollback."""

    deployment_config: Optional[DeploymentConfig] = Field(default=UNSET, alias="DeploymentConfig")
    notification_arns: Optional[list[str]] = Field(default=UNSET, alias="NotificationARNs")
    """Amazon SNS topic Amazon Resource Names (ARNs) to which stack related events are published."""

    timeout_in_minutes: Optional[int] = Field(default=UNSET, alias="TimeoutInMinutes")
    """The amount of time within which stack creation should complete."""

    capabilities: Optional[list[CapabilityOrStr]] = Field(default=UNSET, alias="Capabilities")
    """The capabilities allowed in the stack."""

    outputs: Optional[list[Output]] = Field(default=UNSET, alias="Outputs")
    """A list of output structures."""

    role_arn: Optional[str] = Field(default=UNSET, alias="RoleARN")
    """The Amazon Resource Name (ARN) of an IAM role that's associated with the stack. During a stack operation,
    CloudFormation uses this role's credentials to make calls on your behalf."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """A list of Tags that specify information about the stack."""

    enable_termination_protection: Optional[bool] = Field(default=UNSET, alias="EnableTerminationProtection")
    """Whether termination protection is enabled for the stack. For nested stacks, termination protection is set on the
    root stack and can't be changed directly on the nested stack. For more information, see Protect a CloudFormation
    stack from being deleted in the CloudFormation User Guide."""

    parent_id: Optional[str] = Field(default=UNSET, alias="ParentId")
    """For nested stacks, the stack ID of the direct parent of this stack. For the first level of nested stacks, the
    root stack is also the parent stack. For more information, see Nested stacks in the CloudFormation User Guide."""

    root_id: Optional[str] = Field(default=UNSET, alias="RootId")
    """For nested stacks, the stack ID of the top-level stack to which the nested stack ultimately belongs. For more
    information, see Nested stacks in the CloudFormation User Guide."""

    drift_information: Optional[StackDriftInformation] = Field(default=UNSET, alias="DriftInformation")
    retain_except_on_create: Optional[bool] = Field(default=UNSET, alias="RetainExceptOnCreate")
    """When set to true, newly created resources are deleted when the operation rolls back. This includes newly created
    resources marked with a deletion policy of Retain. Default: false"""

    deletion_mode: Optional[DeletionModeOrStr] = Field(default=UNSET, alias="DeletionMode")
    """Specifies the deletion mode for the stack. Possible values are: STANDARD - Use the standard behavior. Specifying
    this value is the same as not specifying this parameter. FORCE_DELETE_STACK - Delete the stack if it's stuck in a
    DELETE_FAILED state due to resource deletion failure."""

    detailed_status: Optional[DetailedStatusAwsCloudFormationStacksApiOrStr] = Field(
        default=UNSET, alias="DetailedStatus"
    )
    """The detailed status of the resource or stack. If CONFIGURATION_COMPLETE is present, the resource or resource
    configuration phase has completed and the stabilization of the resources is in progress. The StackSets
    CONFIGURATION_COMPLETE when all of the resources in the stack have reached that event. For more information, see
    Understand CloudFormation stack creation events in the CloudFormation User Guide."""

    last_operations: Optional[list[OperationEntry]] = Field(default=UNSET, alias="LastOperations")
    """Information about the most recent operations performed on this stack."""


class StackDict(TypedDict):
    stack_id: NotRequired[str]
    stack_name: str
    change_set_id: NotRequired[str]
    description: NotRequired[str]
    parameters: NotRequired[list[ParameterDict]]
    creation_time: RFC3339DateTime
    deletion_time: NotRequired[RFC3339DateTime]
    last_updated_time: NotRequired[RFC3339DateTime]
    rollback_configuration: NotRequired[RollbackConfigurationDict]
    stack_status: StackStatusOrStr
    stack_status_reason: NotRequired[str]
    disable_rollback: NotRequired[bool]
    deployment_config: NotRequired[DeploymentConfigDict]
    notification_arns: NotRequired[list[str]]
    timeout_in_minutes: NotRequired[int]
    capabilities: NotRequired[list[CapabilityOrStr]]
    outputs: NotRequired[list[OutputDict]]
    role_arn: NotRequired[str]
    tags: NotRequired[list[TagModelDict]]
    enable_termination_protection: NotRequired[bool]
    parent_id: NotRequired[str]
    root_id: NotRequired[str]
    drift_information: NotRequired[StackDriftInformationDict]
    retain_except_on_create: NotRequired[bool]
    deletion_mode: NotRequired[DeletionModeOrStr]
    detailed_status: NotRequired[DetailedStatusAwsCloudFormationStacksApiOrStr]
    last_operations: NotRequired[list[OperationEntryDict]]
