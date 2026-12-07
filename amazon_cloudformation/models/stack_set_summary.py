from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .auto_deployment import AutoDeployment, AutoDeploymentDict
from .enums.drift_status_stack_set_summary import DriftStatusStackSetSummaryOrStr
from .enums.permission_model_variant_itcvzh import PermissionModelVariantItcvzhOrStr
from .enums.status_aws_cloud_formation_stack_set_api import StatusAwsCloudFormationStackSetApiOrStr
from .managed_execution import ManagedExecution, ManagedExecutionDict


class StackSetSummary(SdkBaseModel):
    stack_set_name: Optional[str] = Field(default=UNSET, alias="StackSetName")
    """The name of the StackSet."""

    stack_set_id: Optional[str] = Field(default=UNSET, alias="StackSetId")
    """The ID of the StackSet."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description of the StackSet that you specify when the StackSet is created or updated."""

    status: Optional[StatusAwsCloudFormationStackSetApiOrStr] = Field(default=UNSET, alias="Status")
    """The status of the StackSet."""

    auto_deployment: Optional[AutoDeployment] = Field(default=UNSET, alias="AutoDeployment")
    permission_model: Optional[PermissionModelVariantItcvzhOrStr] = Field(default=UNSET, alias="PermissionModel")
    """Describes how the IAM roles required for StackSet operations are created. With self-managed permissions, you must
    create the administrator and execution roles required to deploy to target accounts. For more information, see Grant
    self-managed permissions. With service-managed permissions, StackSets automatically creates the IAM roles required
    to deploy to accounts managed by Organizations. For more information, see Activate trusted access for StackSets with
    Organizations."""

    drift_status: Optional[DriftStatusStackSetSummaryOrStr] = Field(default=UNSET, alias="DriftStatus")
    """Status of the StackSet's actual configuration compared to its expected template and parameter configuration.
    DRIFTED: One or more of the stack instances belonging to the StackSet differs from the expected template and
    parameter configuration. A stack instance is considered to have drifted if one or more of the resources in the
    associated stack have drifted. NOT_CHECKED: CloudFormation hasn't checked the StackSet for drift. IN_SYNC: All the
    stack instances belonging to the StackSet match the expected template and parameter configuration. UNKNOWN: This
    value is reserved for future use."""

    last_drift_check_timestamp: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastDriftCheckTimestamp")
    """Most recent time when CloudFormation performed a drift detection operation on the StackSet. This value will be
    NULL for any StackSet that drift detection hasn't yet been performed on."""

    managed_execution: Optional[ManagedExecution] = Field(default=UNSET, alias="ManagedExecution")


class StackSetSummaryDict(TypedDict):
    stack_set_name: NotRequired[str]
    stack_set_id: NotRequired[str]
    description: NotRequired[str]
    status: NotRequired[StatusAwsCloudFormationStackSetApiOrStr]
    auto_deployment: NotRequired[AutoDeploymentDict]
    permission_model: NotRequired[PermissionModelVariantItcvzhOrStr]
    drift_status: NotRequired[DriftStatusStackSetSummaryOrStr]
    last_drift_check_timestamp: NotRequired[RFC3339DateTime]
    managed_execution: NotRequired[ManagedExecutionDict]
