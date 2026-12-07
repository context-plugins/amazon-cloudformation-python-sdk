from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .auto_deployment import AutoDeployment, AutoDeploymentDict
from .enums.capability import CapabilityOrStr
from .enums.permission_model_variant_itcvzh import PermissionModelVariantItcvzhOrStr
from .enums.status_aws_cloud_formation_stack_set_api import StatusAwsCloudFormationStackSetApiOrStr
from .managed_execution import ManagedExecution, ManagedExecutionDict
from .parameter import Parameter, ParameterDict
from .stack_set_drift_detection_details import StackSetDriftDetectionDetails, StackSetDriftDetectionDetailsDict
from .tag_model import TagModel, TagModelDict


class StackSet(SdkBaseModel):
    stack_set_name: Optional[str] = Field(default=UNSET, alias="StackSetName")
    """The name that's associated with the StackSet."""

    stack_set_id: Optional[str] = Field(default=UNSET, alias="StackSetId")
    """The ID of the StackSet."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description of the StackSet that you specify when the StackSet is created or updated."""

    status: Optional[StatusAwsCloudFormationStackSetApiOrStr] = Field(default=UNSET, alias="Status")
    """The status of the StackSet."""

    template_body: Optional[str] = Field(default=UNSET, alias="TemplateBody")
    """The structure that contains the body of the template that was used to create or update the StackSet."""

    parameters: Optional[list[Parameter]] = Field(default=UNSET, alias="Parameters")
    """A list of input parameters for a StackSet."""

    capabilities: Optional[list[CapabilityOrStr]] = Field(default=UNSET, alias="Capabilities")
    """The capabilities that are allowed in the StackSet. Some StackSet templates might include resources that can
    affect permissions in your Amazon Web Services account—for example, by creating new Identity and Access Management
    (IAM) users. For more information, see Acknowledging IAM resources in CloudFormation templates."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """A list of tags that specify information about the StackSet. A maximum number of 50 tags can be specified."""

    stack_set_arn: Optional[str] = Field(default=UNSET, alias="StackSetARN")
    """The Amazon Resource Name (ARN) of the StackSet."""

    administration_role_arn: Optional[str] = Field(default=UNSET, alias="AdministrationRoleARN")
    """The Amazon Resource Name (ARN) of the IAM role used to create or update the stack set. Use customized
    administrator roles to control which users or groups can manage specific StackSets within the same administrator
    account. For more information, see Prerequisites for using CloudFormation StackSets in the CloudFormation User
    Guide."""

    execution_role_name: Optional[str] = Field(default=UNSET, alias="ExecutionRoleName")
    """The name of the IAM execution role used to create or update the StackSet. Use customized execution roles to
    control which stack resources users and groups can include in their StackSets."""

    stack_set_drift_detection_details: Optional[StackSetDriftDetectionDetails] = Field(
        default=UNSET, alias="StackSetDriftDetectionDetails"
    )
    auto_deployment: Optional[AutoDeployment] = Field(default=UNSET, alias="AutoDeployment")
    permission_model: Optional[PermissionModelVariantItcvzhOrStr] = Field(default=UNSET, alias="PermissionModel")
    """Describes how the IAM roles required for StackSet operations are created. With self-managed permissions, you must
    create the administrator and execution roles required to deploy to target accounts. For more information, see Grant
    self-managed permissions. With service-managed permissions, StackSets automatically creates the IAM roles required
    to deploy to accounts managed by Organizations. For more information, see Activate trusted access for StackSets with
    Organizations."""

    organizational_unit_ids: Optional[list[str]] = Field(default=UNSET, alias="OrganizationalUnitIds")
    """[Service-managed permissions] The organization root ID or organizational unit (OU) IDs that you specified for
    DeploymentTargets."""

    managed_execution: Optional[ManagedExecution] = Field(default=UNSET, alias="ManagedExecution")
    regions: Optional[list[str]] = Field(default=UNSET, alias="Regions")
    """Returns a list of all Amazon Web Services Regions the given StackSet has stack instances deployed in. The Amazon
    Web Services Regions list output is in no particular order."""


class StackSetDict(TypedDict):
    stack_set_name: NotRequired[str]
    stack_set_id: NotRequired[str]
    description: NotRequired[str]
    status: NotRequired[StatusAwsCloudFormationStackSetApiOrStr]
    template_body: NotRequired[str]
    parameters: NotRequired[list[ParameterDict]]
    capabilities: NotRequired[list[CapabilityOrStr]]
    tags: NotRequired[list[TagModelDict]]
    stack_set_arn: NotRequired[str]
    administration_role_arn: NotRequired[str]
    execution_role_name: NotRequired[str]
    stack_set_drift_detection_details: NotRequired[StackSetDriftDetectionDetailsDict]
    auto_deployment: NotRequired[AutoDeploymentDict]
    permission_model: NotRequired[PermissionModelVariantItcvzhOrStr]
    organizational_unit_ids: NotRequired[list[str]]
    managed_execution: NotRequired[ManagedExecutionDict]
    regions: NotRequired[list[str]]
