from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .auto_deployment import AutoDeployment, AutoDeploymentDict
from .enums.call_as_aws_cloud_formation_stack_set_api import CallAsAwsCloudFormationStackSetApiOrStr
from .enums.capability import CapabilityOrStr
from .enums.permission_model import PermissionModelOrStr
from .managed_execution import ManagedExecution, ManagedExecutionDict
from .parameter import Parameter, ParameterDict
from .tag_model import TagModel, TagModelDict


class ActionCreateStackSetRequest(SdkBaseModel):
    action: Literal["CreateStackSet"] = Field(default="CreateStackSet", alias="Action")
    version: Literal["2010-05-15"] = Field(default="2010-05-15", alias="Version")
    stack_set_name: str = Field(alias="StackSetName")
    """The name to associate with the StackSet. The name must be unique in the Region where you create your StackSet. A
    stack name can contain only alphanumeric characters (case-sensitive) and hyphens. It must start with an alphabetic
    character and can't be longer than 128 characters."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description of the StackSet. You can use the description to identify the StackSet's purpose or other important
    information."""

    template_body: Optional[str] = Field(default=UNSET, alias="TemplateBody")
    """The structure that contains the template body, with a minimum length of 1 byte and a maximum length of 51,200
    bytes. Conditional: You must specify either the TemplateBody or the TemplateURL parameter, but not both."""

    template_url: Optional[str] = Field(default=UNSET, alias="TemplateURL")
    """The URL of a file that contains the template body. The URL must point to a template (maximum size: 1 MB) that's
    located in an Amazon S3 bucket or a Systems Manager document. The location for an Amazon S3 bucket must start with
    https://. S3 static website URLs are not supported. Conditional: You must specify either the TemplateBody or the
    TemplateURL parameter, but not both."""

    stack_id: Optional[str] = Field(default=UNSET, alias="StackId")
    """The stack ID you are importing into a new StackSet. Specify the Amazon Resource Name (ARN) of the stack."""

    parameters: Optional[list[Parameter]] = Field(default=UNSET, alias="Parameters")
    """The input parameters for the StackSet template."""

    capabilities: Optional[list[CapabilityOrStr]] = Field(default=UNSET, alias="Capabilities")
    """In some cases, you must explicitly acknowledge that your StackSet template contains certain capabilities in order
    for CloudFormation to create the StackSet and related stack instances. CAPABILITY_IAM and CAPABILITY_NAMED_IAM Some
    stack templates might include resources that can affect permissions in your Amazon Web Services account; for
    example, by creating new IAM users. For those StackSets, you must explicitly acknowledge this by specifying one of
    these capabilities. The following IAM resources require you to specify either the CAPABILITY_IAM or
    CAPABILITY_NAMED_IAM capability. If you have I"""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """The key-value pairs to associate with this StackSet and the stacks created from it. CloudFormation also
    propagates these tags to supported resources that are created in the stacks. A maximum number of 50 tags can be
    specified. If you specify tags as part of a CreateStackSet action, CloudFormation checks to see if you have the
    required IAM permission to tag resources. If you don't, the entire CreateStackSet action fails with an access denied
    error, and the StackSet is not created."""

    administration_role_arn: Optional[str] = Field(default=UNSET, alias="AdministrationRoleARN")
    """The Amazon Resource Name (ARN) of the IAM role to use to create this StackSet. Specify an IAM role only if you
    are using customized administrator roles to control which users or groups can manage specific StackSets within the
    same administrator account. For more information, see Grant self-managed permissions in the CloudFormation User
    Guide. Valid only if the permissions model is SELF_MANAGED."""

    execution_role_name: Optional[str] = Field(default=UNSET, alias="ExecutionRoleName")
    """The name of the IAM execution role to use to create the StackSet. If you do not specify an execution role,
    CloudFormation uses the AWSCloudFormationStackSetExecutionRole role for the StackSet operation. Specify an IAM role
    only if you are using customized execution roles to control which stack resources users and groups can include in
    their StackSets. Valid only if the permissions model is SELF_MANAGED."""

    permission_model: Optional[PermissionModelOrStr] = Field(default=UNSET, alias="PermissionModel")
    """Describes how the IAM roles required for StackSet operations are created. By default, SELF-MANAGED is specified.
    With self-managed permissions, you must create the administrator and execution roles required to deploy to target
    accounts. For more information, see Grant self-managed permissions. With service-managed permissions, StackSets
    automatically creates the IAM roles required to deploy to accounts managed by Organizations. For more information,
    see Activate trusted access for StackSets with Organizations."""

    auto_deployment: Optional[AutoDeployment] = Field(default=UNSET, alias="AutoDeployment")
    call_as: Optional[CallAsAwsCloudFormationStackSetApiOrStr] = Field(default=UNSET, alias="CallAs")
    """Specifies whether you are acting as an account administrator in the organization's management account or as a
    delegated administrator in a member account. By default, SELF is specified. Use SELF for StackSets with self-managed
    permissions. To create a StackSet with service-managed permissions while signed in to the management account,
    specify SELF. To create a StackSet with service-managed permissions while signed in to a delegated administrator
    account, specify DELEGATED_ADMIN. Your Amazon Web Services account must be registered as a delegated admin in the
    management account. For more informa"""

    client_request_token: Optional[str] = Field(default=UNSET, alias="ClientRequestToken")
    """A unique identifier for this CreateStackSet request. Specify this token if you plan to retry requests so that
    CloudFormation knows that you're not attempting to create another StackSet with the same name. You might retry
    CreateStackSet requests to ensure that CloudFormation successfully received them. If you don't specify an operation
    ID, the SDK generates one automatically."""

    managed_execution: Optional[ManagedExecution] = Field(default=UNSET, alias="ManagedExecution")


class ActionCreateStackSetRequestDict(TypedDict):
    action: Literal["CreateStackSet"]
    version: Literal["2010-05-15"]
    stack_set_name: str
    description: NotRequired[str]
    template_body: NotRequired[str]
    template_url: NotRequired[str]
    stack_id: NotRequired[str]
    parameters: NotRequired[list[ParameterDict]]
    capabilities: NotRequired[list[CapabilityOrStr]]
    tags: NotRequired[list[TagModelDict]]
    administration_role_arn: NotRequired[str]
    execution_role_name: NotRequired[str]
    permission_model: NotRequired[PermissionModelOrStr]
    auto_deployment: NotRequired[AutoDeploymentDict]
    call_as: NotRequired[CallAsAwsCloudFormationStackSetApiOrStr]
    client_request_token: NotRequired[str]
    managed_execution: NotRequired[ManagedExecutionDict]
