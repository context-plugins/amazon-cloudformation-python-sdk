from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.drift_status import DriftStatusOrStr
from .enums.status_aws_cloud_formation_stack_instance_api import StatusAwsCloudFormationStackInstanceApiOrStr
from .parameter import Parameter, ParameterDict
from .stack_instance_comprehensive_status import StackInstanceComprehensiveStatus, StackInstanceComprehensiveStatusDict


class StackInstance(SdkBaseModel):
    stack_set_id: Optional[str] = Field(default=UNSET, alias="StackSetId")
    """The name or unique ID of the StackSet that the stack instance is associated with."""

    region: Optional[str] = Field(default=UNSET, alias="Region")
    """The name of the Amazon Web Services Region that the stack instance is associated with."""

    account: Optional[str] = Field(default=UNSET, alias="Account")
    """[Self-managed permissions] The name of the Amazon Web Services account that the stack instance is associated
    with."""

    stack_id: Optional[str] = Field(default=UNSET, alias="StackId")
    """The ID of the stack instance."""

    parameter_overrides: Optional[list[Parameter]] = Field(default=UNSET, alias="ParameterOverrides")
    """A list of parameters from the StackSet template whose values have been overridden in this stack instance."""

    status: Optional[StatusAwsCloudFormationStackInstanceApiOrStr] = Field(default=UNSET, alias="Status")
    """The status of the stack instance, in terms of its synchronization with its associated stack set. INOPERABLE: A
    DeleteStackInstances operation has failed and left the stack in an unstable state. Stacks in this state are excluded
    from further UpdateStackSet operations. You might need to perform a DeleteStackInstances operation, with
    RetainStacks set to true, to delete the stack instance, and then delete the stack manually. INOPERABLE can be
    returned here when the cause is a failed import. If it's due to a failed import, the operation can be retried once
    the failures are fixed. To see if this is"""

    stack_instance_status: Optional[StackInstanceComprehensiveStatus] = Field(
        default=UNSET, alias="StackInstanceStatus"
    )
    status_reason: Optional[str] = Field(default=UNSET, alias="StatusReason")
    """The explanation for the specific status code that's assigned to this stack instance."""

    organizational_unit_id: Optional[str] = Field(default=UNSET, alias="OrganizationalUnitId")
    """[Service-managed permissions] The organization root ID or organizational unit (OU) IDs that you specified for
    DeploymentTargets."""

    drift_status: Optional[DriftStatusOrStr] = Field(default=UNSET, alias="DriftStatus")
    """Status of the stack instance's actual configuration compared to the expected template and parameter configuration
    of the StackSet it belongs to. DRIFTED: The stack differs from the expected template and parameter configuration of
    the StackSet it belongs to. A stack instance is considered to have drifted if one or more of the resources in the
    associated stack have drifted. NOT_CHECKED: CloudFormation hasn't checked if the stack instance differs from its
    expected StackSet configuration. IN_SYNC: The stack instance's actual configuration matches its expected StackSset
    configuration. UNKNOWN: This"""

    last_drift_check_timestamp: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastDriftCheckTimestamp")
    """Most recent time when CloudFormation performed a drift detection operation on the stack instance. This value will
    be NULL for any stack instance that drift detection hasn't yet been performed on."""

    last_operation_id: Optional[str] = Field(default=UNSET, alias="LastOperationId")
    """The last unique ID of a StackSet operation performed on a stack instance."""


class StackInstanceDict(TypedDict):
    stack_set_id: NotRequired[str]
    region: NotRequired[str]
    account: NotRequired[str]
    stack_id: NotRequired[str]
    parameter_overrides: NotRequired[list[ParameterDict]]
    status: NotRequired[StatusAwsCloudFormationStackInstanceApiOrStr]
    stack_instance_status: NotRequired[StackInstanceComprehensiveStatusDict]
    status_reason: NotRequired[str]
    organizational_unit_id: NotRequired[str]
    drift_status: NotRequired[DriftStatusOrStr]
    last_drift_check_timestamp: NotRequired[RFC3339DateTime]
    last_operation_id: NotRequired[str]
