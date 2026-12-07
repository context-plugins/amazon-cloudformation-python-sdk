from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .auto_deployment import AutoDeployment, AutoDeploymentDict
from .deployment_targets import DeploymentTargets, DeploymentTargetsDict
from .enums.call_as_variant_lzhhnh import CallAsVariantLzhhnhOrStr
from .enums.capability import CapabilityOrStr
from .enums.permission_model_variant_tsxphv import PermissionModelVariantTsxphvOrStr
from .managed_execution import ManagedExecution, ManagedExecutionDict
from .parameter import Parameter, ParameterDict
from .stack_set_operation_preferences import StackSetOperationPreferences, StackSetOperationPreferencesDict
from .tag_model import TagModel, TagModelDict


class ActionUpdateStackSetRequest(SdkBaseModel):
    action: Literal["UpdateStackSet"] = Field(default="UpdateStackSet", alias="Action")
    version: Literal["2010-05-15"] = Field(default="2010-05-15", alias="Version")
    stack_set_name: str = Field(alias="StackSetName")
    """The name or unique ID of the StackSet that you want to update."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A brief description of updates that you are making."""

    template_body: Optional[str] = Field(default=UNSET, alias="TemplateBody")
    """The structure that contains the template body, with a minimum length of 1 byte and a maximum length of 51,200
    bytes. Conditional: You must specify only one of the following parameters: TemplateBody or TemplateURL—or set
    UsePreviousTemplate to true."""

    template_url: Optional[str] = Field(default=UNSET, alias="TemplateURL")
    """The URL of a file that contains the template body. The URL must point to a template (maximum size: 1 MB) that is
    located in an Amazon S3 bucket or a Systems Manager document. The location for an Amazon S3 bucket must start with
    https://. S3 static website URLs are not supported. Conditional: You must specify only one of the following
    parameters: TemplateBody or TemplateURL—or set UsePreviousTemplate to true."""

    use_previous_template: Optional[bool] = Field(default=UNSET, alias="UsePreviousTemplate")
    """Use the existing template that's associated with the StackSet that you're updating. Conditional: You must specify
    only one of the following parameters: TemplateBody or TemplateURL—or set UsePreviousTemplate to true."""

    parameters: Optional[list[Parameter]] = Field(default=UNSET, alias="Parameters")
    """A list of input parameters for the StackSet template."""

    capabilities: Optional[list[CapabilityOrStr]] = Field(default=UNSET, alias="Capabilities")
    """In some cases, you must explicitly acknowledge that your stack template contains certain capabilities in order
    for CloudFormation to update the StackSet and its associated stack instances. CAPABILITY_IAM and
    CAPABILITY_NAMED_IAM Some stack templates might include resources that can affect permissions in your Amazon Web
    Services account, for example, by creating new IAM users. For those stacks sets, you must explicitly acknowledge
    this by specifying one of these capabilities. The following IAM resources require you to specify either the
    CAPABILITY_IAM or CAPABILITY_NAMED_IAM capability. If you"""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """The key-value pairs to associate with this StackSet and the stacks created from it. CloudFormation also
    propagates these tags to supported resources that are created in the stacks. You can specify a maximum number of 50
    tags. If you specify tags for this parameter, those tags replace any list of tags that are currently associated with
    this StackSet. This means: If you don't specify this parameter, CloudFormation doesn't modify the stack's tags. If
    you specify any tags using this parameter, you must specify all the tags that you want associated with this
    StackSet, even tags you've specified bef"""

    operation_preferences: Optional[StackSetOperationPreferences] = Field(default=UNSET, alias="OperationPreferences")
    administration_role_arn: Optional[str] = Field(default=UNSET, alias="AdministrationRoleARN")
    """[Self-managed permissions] The Amazon Resource Name (ARN) of the IAM role to use to update this StackSet. Specify
    an IAM role only if you are using customized administrator roles to control which users or groups can manage
    specific StackSets within the same administrator account. For more information, see Grant self-managed permissions
    in the CloudFormation User Guide. If you specified a customized administrator role when you created the StackSet,
    you must specify a customized administrator role, even if it is the same customized administrator role used with
    this StackSet previously."""

    execution_role_name: Optional[str] = Field(default=UNSET, alias="ExecutionRoleName")
    """[Self-managed permissions] The name of the IAM execution role to use to update the stack set. If you do not
    specify an execution role, CloudFormation uses the AWSCloudFormationStackSetExecutionRole role for the StackSet
    operation. Specify an IAM role only if you are using customized execution roles to control which stack resources
    users and groups can include in their StackSets. If you specify a customized execution role, CloudFormation uses
    that role to update the stack. If you do not specify a customized execution role, CloudFormation performs the update
    using the role previously associated"""

    deployment_targets: Optional[DeploymentTargets] = Field(default=UNSET, alias="DeploymentTargets")
    permission_model: Optional[PermissionModelVariantTsxphvOrStr] = Field(default=UNSET, alias="PermissionModel")
    """Describes how the IAM roles required for StackSet operations are created. You cannot modify PermissionModel if
    there are stack instances associated with your stack set. With self-managed permissions, you must create the
    administrator and execution roles required to deploy to target accounts. For more information, see Grant
    self-managed permissions. With service-managed permissions, StackSets automatically creates the IAM roles required
    to deploy to accounts managed by Organizations. For more information, see Activate trusted access for StackSets with
    Organizations."""

    auto_deployment: Optional[AutoDeployment] = Field(default=UNSET, alias="AutoDeployment")
    operation_id: Optional[str] = Field(default=UNSET, alias="OperationId")
    """The unique ID for this StackSet operation. The operation ID also functions as an idempotency token, to ensure
    that CloudFormation performs the StackSet operation only once, even if you retry the request multiple times. You
    might retry StackSet operation requests to ensure that CloudFormation successfully received them. If you don't
    specify an operation ID, CloudFormation generates one automatically. Repeating this StackSet operation with a new
    operation ID retries all stack instances whose status is OUTDATED."""

    accounts: Optional[list[str]] = Field(default=UNSET, alias="Accounts")
    """[Self-managed permissions] The accounts in which to update associated stack instances. If you specify accounts,
    you must also specify the Amazon Web Services Regions in which to update StackSet instances. To update all the stack
    instances associated with this StackSet, don't specify the Accounts or Regions properties. If the StackSet update
    includes changes to the template (that is, if the TemplateBody or TemplateURL properties are specified), or the
    Parameters property, CloudFormation marks all stack instances with a status of OUTDATED prior to updating the stack
    instances in the specified ac"""

    regions: Optional[list[str]] = Field(default=UNSET, alias="Regions")
    """The Amazon Web Services Regions in which to update associated stack instances. If you specify Regions, you must
    also specify accounts in which to update StackSet instances. To update all the stack instances associated with this
    StackSet, do not specify the Accounts or Regions properties. If the StackSet update includes changes to the template
    (that is, if the TemplateBody or TemplateURL properties are specified), or the Parameters property, CloudFormation
    marks all stack instances with a status of OUTDATED prior to updating the stack instances in the specified accounts
    and Regions. If the Stac"""

    call_as: Optional[CallAsVariantLzhhnhOrStr] = Field(default=UNSET, alias="CallAs")
    """[Service-managed permissions] Specifies whether you are acting as an account administrator in the organization's
    management account or as a delegated administrator in a member account. By default, SELF is specified. Use SELF for
    StackSets with self-managed permissions. If you are signed in to the management account, specify SELF. If you are
    signed in to a delegated administrator account, specify DELEGATED_ADMIN. Your Amazon Web Services account must be
    registered as a delegated administrator in the management account. For more information, see Register a delegated
    administrator in the CloudFor"""

    managed_execution: Optional[ManagedExecution] = Field(default=UNSET, alias="ManagedExecution")


class ActionUpdateStackSetRequestDict(TypedDict):
    action: Literal["UpdateStackSet"]
    version: Literal["2010-05-15"]
    stack_set_name: str
    description: NotRequired[str]
    template_body: NotRequired[str]
    template_url: NotRequired[str]
    use_previous_template: NotRequired[bool]
    parameters: NotRequired[list[ParameterDict]]
    capabilities: NotRequired[list[CapabilityOrStr]]
    tags: NotRequired[list[TagModelDict]]
    operation_preferences: NotRequired[StackSetOperationPreferencesDict]
    administration_role_arn: NotRequired[str]
    execution_role_name: NotRequired[str]
    deployment_targets: NotRequired[DeploymentTargetsDict]
    permission_model: NotRequired[PermissionModelVariantTsxphvOrStr]
    auto_deployment: NotRequired[AutoDeploymentDict]
    operation_id: NotRequired[str]
    accounts: NotRequired[list[str]]
    regions: NotRequired[list[str]]
    call_as: NotRequired[CallAsVariantLzhhnhOrStr]
    managed_execution: NotRequired[ManagedExecutionDict]
