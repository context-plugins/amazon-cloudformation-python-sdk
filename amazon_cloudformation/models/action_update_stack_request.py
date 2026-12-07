from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .deployment_config import DeploymentConfig, DeploymentConfigDict
from .enums.capability import CapabilityOrStr
from .parameter import Parameter, ParameterDict
from .rollback_configuration import RollbackConfiguration, RollbackConfigurationDict
from .tag_model import TagModel, TagModelDict


class ActionUpdateStackRequest(SdkBaseModel):
    action: Literal["UpdateStack"] = Field(default="UpdateStack", alias="Action")
    version: Literal["2010-05-15"] = Field(default="2010-05-15", alias="Version")
    stack_name: str = Field(alias="StackName")
    """The name or unique stack ID of the stack to update."""

    template_body: Optional[str] = Field(default=UNSET, alias="TemplateBody")
    """Structure that contains the template body with a minimum length of 1 byte and a maximum length of 51,200 bytes.
    Conditional: You must specify only one of the following parameters: TemplateBody, TemplateURL, or set the
    UsePreviousTemplate to true."""

    template_url: Optional[str] = Field(default=UNSET, alias="TemplateURL")
    """The URL of a file that contains the template body. The URL must point to a template that's located in an Amazon
    S3 bucket or a Systems Manager document. The location for an Amazon S3 bucket must start with https://. Conditional:
    You must specify only one of the following parameters: TemplateBody, TemplateURL, or set the UsePreviousTemplate to
    true."""

    use_previous_template: Optional[bool] = Field(default=UNSET, alias="UsePreviousTemplate")
    """Reuse the existing template that is associated with the stack that you are updating. When using templates with
    the AWS::LanguageExtensions transform, provide the template instead of using UsePreviousTemplate to ensure new
    parameter values and Systems Manager parameter updates are applied correctly. For more information, see
    AWS::LanguageExtensions transform. Conditional: You must specify only one of the following parameters: TemplateBody,
    TemplateURL, or set the UsePreviousTemplate to true."""

    stack_policy_during_update_body: Optional[str] = Field(default=UNSET, alias="StackPolicyDuringUpdateBody")
    """Structure that contains the temporary overriding stack policy body. You can specify either the
    StackPolicyDuringUpdateBody or the StackPolicyDuringUpdateURL parameter, but not both. If you want to update
    protected resources, specify a temporary overriding stack policy during this update. If you don't specify a stack
    policy, the current policy that is associated with the stack will be used."""

    stack_policy_during_update_url: Optional[str] = Field(default=UNSET, alias="StackPolicyDuringUpdateURL")
    """Location of a file that contains the temporary overriding stack policy. The URL must point to a policy (max size:
    16KB) located in an S3 bucket in the same Region as the stack. The location for an Amazon S3 bucket must start with
    https://. URLs from S3 static websites are not supported. You can specify either the StackPolicyDuringUpdateBody or
    the StackPolicyDuringUpdateURL parameter, but not both. If you want to update protected resources, specify a
    temporary overriding stack policy during this update. If you don't specify a stack policy, the current policy that
    is associated with the stack w"""

    parameters: Optional[list[Parameter]] = Field(default=UNSET, alias="Parameters")
    """A list of Parameter structures that specify input parameters for the stack. For more information, see the
    Parameter data type."""

    capabilities: Optional[list[CapabilityOrStr]] = Field(default=UNSET, alias="Capabilities")
    """In some cases, you must explicitly acknowledge that your stack template contains certain capabilities in order
    for CloudFormation to update the stack. CAPABILITY_IAM and CAPABILITY_NAMED_IAM Some stack templates might include
    resources that can affect permissions in your Amazon Web Services account, for example, by creating new IAM users.
    For those stacks, you must explicitly acknowledge this by specifying one of these capabilities. The following IAM
    resources require you to specify either the CAPABILITY_IAM or CAPABILITY_NAMED_IAM capability. If you have IAM
    resources, you can specify either"""

    resource_types: Optional[list[str]] = Field(default=UNSET, alias="ResourceTypes")
    """Specifies which resource types you can work with, such as AWS::EC2::Instance or Custom::MyCustomInstance. If the
    list of resource types doesn't include a resource that you're updating, the stack update fails. By default,
    CloudFormation grants permissions to all resource types. IAM uses this parameter for CloudFormation-specific
    condition keys in IAM policies. For more information, see Control CloudFormation access with Identity and Access
    Management. Only one of the Capabilities and ResourceType parameters can be specified."""

    role_arn: Optional[str] = Field(default=UNSET, alias="RoleARN")
    """The Amazon Resource Name (ARN) of an IAM role that CloudFormation assumes to update the stack. CloudFormation
    uses the role's credentials to make calls on your behalf. CloudFormation always uses this role for all future
    operations on the stack. Provided that users have permission to operate on the stack, CloudFormation uses this role
    even if the users don't have permission to pass it. Ensure that the role grants least privilege. If you don't
    specify a value, CloudFormation uses the role that was previously associated with the stack. If no role is
    available, CloudFormation uses a temporary sess"""

    rollback_configuration: Optional[RollbackConfiguration] = Field(default=UNSET, alias="RollbackConfiguration")
    stack_policy_body: Optional[str] = Field(default=UNSET, alias="StackPolicyBody")
    """Structure that contains a new stack policy body. You can specify either the StackPolicyBody or the StackPolicyURL
    parameter, but not both. You might update the stack policy, for example, in order to protect a new resource that you
    created during a stack update. If you don't specify a stack policy, the current policy that is associated with the
    stack is unchanged."""

    stack_policy_url: Optional[str] = Field(default=UNSET, alias="StackPolicyURL")
    """Location of a file that contains the updated stack policy. The URL must point to a policy (max size: 16KB)
    located in an S3 bucket in the same Region as the stack. The location for an Amazon S3 bucket must start with
    https://. URLs from S3 static websites are not supported. You can specify either the StackPolicyBody or the
    StackPolicyURL parameter, but not both. You might update the stack policy, for example, in order to protect a new
    resource that you created during a stack update. If you don't specify a stack policy, the current policy that is
    associated with the stack is unchanged."""

    notification_arns: Optional[list[str]] = Field(default=UNSET, alias="NotificationARNs")
    """Amazon Simple Notification Service topic Amazon Resource Names (ARNs) that CloudFormation associates with the
    stack. Specify an empty list to remove all notification topics."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """Key-value pairs to associate with this stack. CloudFormation also propagates these tags to supported resources in
    the stack. You can specify a maximum number of 50 tags. If you don't specify this parameter, CloudFormation doesn't
    modify the stack's tags. If you specify an empty value, CloudFormation removes all associated tags."""

    disable_rollback: Optional[bool] = Field(default=UNSET, alias="DisableRollback")
    """Preserve the state of previously provisioned resources when an operation fails. Default: False"""

    client_request_token: Optional[str] = Field(default=UNSET, alias="ClientRequestToken")
    """A unique identifier for this UpdateStack request. Specify this token if you plan to retry requests so that
    CloudFormation knows that you're not attempting to update a stack with the same name. You might retry UpdateStack
    requests to ensure that CloudFormation successfully received them. All events triggered by a given stack operation
    are assigned the same client request token, which you can use to track operations. For example, if you execute a
    CreateStack operation with the token token1, then all the StackEvents generated by that operation will have
    ClientRequestToken set as token1. In the co"""

    retain_except_on_create: Optional[bool] = Field(default=UNSET, alias="RetainExceptOnCreate")
    """When set to true, newly created resources are deleted when the operation rolls back. This includes newly created
    resources marked with a deletion policy of Retain. Default: false"""

    deployment_config: Optional[DeploymentConfig] = Field(default=UNSET, alias="DeploymentConfig")
    disable_validation: Optional[bool] = Field(default=UNSET, alias="DisableValidation")
    """Set to true to disable pre-deployment validations in changeset or stack operations. Default: false"""


class ActionUpdateStackRequestDict(TypedDict):
    action: Literal["UpdateStack"]
    version: Literal["2010-05-15"]
    stack_name: str
    template_body: NotRequired[str]
    template_url: NotRequired[str]
    use_previous_template: NotRequired[bool]
    stack_policy_during_update_body: NotRequired[str]
    stack_policy_during_update_url: NotRequired[str]
    parameters: NotRequired[list[ParameterDict]]
    capabilities: NotRequired[list[CapabilityOrStr]]
    resource_types: NotRequired[list[str]]
    role_arn: NotRequired[str]
    rollback_configuration: NotRequired[RollbackConfigurationDict]
    stack_policy_body: NotRequired[str]
    stack_policy_url: NotRequired[str]
    notification_arns: NotRequired[list[str]]
    tags: NotRequired[list[TagModelDict]]
    disable_rollback: NotRequired[bool]
    client_request_token: NotRequired[str]
    retain_except_on_create: NotRequired[bool]
    deployment_config: NotRequired[DeploymentConfigDict]
    disable_validation: NotRequired[bool]
