from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .change import Change, ChangeDict
from .deployment_config import DeploymentConfig, DeploymentConfigDict
from .enums.capability import CapabilityOrStr
from .enums.deployment_mode_describe_change_set_output import DeploymentModeDescribeChangeSetOutputOrStr
from .enums.execution_status import ExecutionStatusOrStr
from .enums.on_stack_failure_describe_change_set_output import OnStackFailureDescribeChangeSetOutputOrStr
from .enums.stack_drift_status import StackDriftStatusOrStr
from .enums.status_describe_change_set_output import StatusDescribeChangeSetOutputOrStr
from .parameter import Parameter, ParameterDict
from .rollback_configuration import RollbackConfiguration, RollbackConfigurationDict
from .tag_model import TagModel, TagModelDict


class DescribeChangeSetOutput(SdkBaseModel):
    change_set_name: Optional[str] = Field(default=UNSET, alias="ChangeSetName")
    """The name of the change set."""

    change_set_id: Optional[str] = Field(default=UNSET, alias="ChangeSetId")
    """The Amazon Resource Name (ARN) of the change set."""

    stack_id: Optional[str] = Field(default=UNSET, alias="StackId")
    """The Amazon Resource Name (ARN) of the stack that's associated with the change set."""

    stack_name: Optional[str] = Field(default=UNSET, alias="StackName")
    """The name of the stack that's associated with the change set."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """Information about the change set."""

    parameters: Optional[list[Parameter]] = Field(default=UNSET, alias="Parameters")
    """A list of Parameter structures that describes the input parameters and their values used to create the change
    set. For more information, see the Parameter data type."""

    creation_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreationTime")
    """The start time when the change set was created, in UTC."""

    execution_status: Optional[ExecutionStatusOrStr] = Field(default=UNSET, alias="ExecutionStatus")
    """If the change set execution status is AVAILABLE, you can execute the change set. If you can't execute the change
    set, the status indicates why. For example, a change set might be in an UNAVAILABLE state because CloudFormation is
    still creating it or in an OBSOLETE state because the stack was already updated."""

    status: Optional[StatusDescribeChangeSetOutputOrStr] = Field(default=UNSET, alias="Status")
    """The current status of the change set, such as CREATE_PENDING, CREATE_COMPLETE, or FAILED."""

    status_reason: Optional[str] = Field(default=UNSET, alias="StatusReason")
    """A description of the change set's status. For example, if your attempt to create a change set failed,
    CloudFormation shows the error message."""

    stack_drift_status: Optional[StackDriftStatusOrStr] = Field(default=UNSET, alias="StackDriftStatus")
    """The drift status of the stack when the change set was created. Valid values: DRIFTED – The stack has drifted from
    its last deployment. IN_SYNC – The stack is in sync with its last deployment. NOT_CHECKED – CloudFormation doesn’t
    currently return this value. UNKNOWN – The drift status could not be determined. Only present for drift-aware change
    sets."""

    notification_arns: Optional[list[str]] = Field(default=UNSET, alias="NotificationARNs")
    """The ARNs of the Amazon SNS topics that will be associated with the stack if you execute the change set."""

    rollback_configuration: Optional[RollbackConfiguration] = Field(default=UNSET, alias="RollbackConfiguration")
    capabilities: Optional[list[CapabilityOrStr]] = Field(default=UNSET, alias="Capabilities")
    """If you execute the change set, the list of capabilities that were explicitly acknowledged when the change set was
    created."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """If you execute the change set, the tags that will be associated with the stack."""

    changes: Optional[list[Change]] = Field(default=UNSET, alias="Changes")
    """A list of Change structures that describes the resources CloudFormation changes if you execute the change set."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If the output exceeds 1 MB, a string that identifies the next page of changes. If there is no additional page,
    this value is null."""

    include_nested_stacks: Optional[bool] = Field(default=UNSET, alias="IncludeNestedStacks")
    """Verifies if IncludeNestedStacks is set to True."""

    parent_change_set_id: Optional[str] = Field(default=UNSET, alias="ParentChangeSetId")
    """Specifies the change set ID of the parent change set in the current nested change set hierarchy."""

    root_change_set_id: Optional[str] = Field(default=UNSET, alias="RootChangeSetId")
    """Specifies the change set ID of the root change set in the current nested change set hierarchy."""

    on_stack_failure: Optional[OnStackFailureDescribeChangeSetOutputOrStr] = Field(
        default=UNSET, alias="OnStackFailure"
    )
    """Determines what action will be taken if stack creation fails. When this parameter is specified, the
    DisableRollback parameter to the ExecuteChangeSet API operation must not be specified. This must be one of these
    values: DELETE - Deletes the change set if the stack creation fails. This is only valid when the ChangeSetType
    parameter is set to CREATE. If the deletion of the stack fails, the status of the stack is DELETE_FAILED. DO_NOTHING
    - if the stack creation fails, do nothing. This is equivalent to specifying true for the DisableRollback parameter
    to the ExecuteChangeSet API operation. ROLLB"""

    import_existing_resources: Optional[bool] = Field(default=UNSET, alias="ImportExistingResources")
    """Indicates if the change set imports resources that already exist. This parameter can only import resources that
    have custom names in templates. To import resources that do not accept custom names, such as EC2 instances, use the
    resource import feature instead."""

    deployment_mode: Optional[DeploymentModeDescribeChangeSetOutputOrStr] = Field(default=UNSET, alias="DeploymentMode")
    """The deployment mode specified when the change set was created. Valid value is REVERT_DRIFT. Only present for
    drift-aware change sets."""

    deployment_config: Optional[DeploymentConfig] = Field(default=UNSET, alias="DeploymentConfig")


class DescribeChangeSetOutputDict(TypedDict):
    change_set_name: NotRequired[str]
    change_set_id: NotRequired[str]
    stack_id: NotRequired[str]
    stack_name: NotRequired[str]
    description: NotRequired[str]
    parameters: NotRequired[list[ParameterDict]]
    creation_time: NotRequired[RFC3339DateTime]
    execution_status: NotRequired[ExecutionStatusOrStr]
    status: NotRequired[StatusDescribeChangeSetOutputOrStr]
    status_reason: NotRequired[str]
    stack_drift_status: NotRequired[StackDriftStatusOrStr]
    notification_arns: NotRequired[list[str]]
    rollback_configuration: NotRequired[RollbackConfigurationDict]
    capabilities: NotRequired[list[CapabilityOrStr]]
    tags: NotRequired[list[TagModelDict]]
    changes: NotRequired[list[ChangeDict]]
    next_token: NotRequired[str]
    include_nested_stacks: NotRequired[bool]
    parent_change_set_id: NotRequired[str]
    root_change_set_id: NotRequired[str]
    on_stack_failure: NotRequired[OnStackFailureDescribeChangeSetOutputOrStr]
    import_existing_resources: NotRequired[bool]
    deployment_mode: NotRequired[DeploymentModeDescribeChangeSetOutputOrStr]
    deployment_config: NotRequired[DeploymentConfigDict]
