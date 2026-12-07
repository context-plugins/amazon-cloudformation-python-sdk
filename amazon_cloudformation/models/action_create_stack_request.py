from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .deployment_config import DeploymentConfig, DeploymentConfigDict
from .enums.capability import CapabilityOrStr
from .enums.on_failure import OnFailureOrStr
from .parameter import Parameter, ParameterDict
from .rollback_configuration import RollbackConfiguration, RollbackConfigurationDict
from .tag_model import TagModel, TagModelDict


class ActionCreateStackRequest(SdkBaseModel):
    action: Literal["CreateStack"] = Field(default="CreateStack", alias="Action")
    version: Literal["2010-05-15"] = Field(default="2010-05-15", alias="Version")
    stack_name: str = Field(alias="StackName")
    """The name that's associated with the stack. The name must be unique in the Region in which you are creating the
    stack. A stack name can contain only alphanumeric characters (case sensitive) and hyphens. It must start with an
    alphabetical character and can't be longer than 128 characters."""

    template_body: Optional[str] = Field(default=UNSET, alias="TemplateBody")
    """Structure that contains the template body with a minimum length of 1 byte and a maximum length of 51,200 bytes.
    Conditional: You must specify either TemplateBody or TemplateURL, but not both."""

    template_url: Optional[str] = Field(default=UNSET, alias="TemplateURL")
    """The URL of a file that contains the template body. The URL must point to a template (max size: 1 MB) that's
    located in an Amazon S3 bucket or a Systems Manager document. The location for an Amazon S3 bucket must start with
    https://. URLs from S3 static websites are not supported. Conditional: You must specify either the TemplateBody or
    the TemplateURL parameter, but not both."""

    parameters: Optional[list[Parameter]] = Field(default=UNSET, alias="Parameters")
    """A list of Parameter structures that specify input parameters for the stack. For more information, see the
    Parameter data type."""

    disable_rollback: Optional[bool] = Field(default=UNSET, alias="DisableRollback")
    """Set to true to disable rollback of the stack if stack creation failed. You can specify either DisableRollback or
    OnFailure, but not both. Default: false"""

    rollback_configuration: Optional[RollbackConfiguration] = Field(default=UNSET, alias="RollbackConfiguration")
    timeout_in_minutes: Optional[int] = Field(default=UNSET, alias="TimeoutInMinutes")
    """The amount of time that can pass before the stack status becomes CREATE_FAILED; if DisableRollback is not set or
    is set to false, the stack will be rolled back."""

    notification_arns: Optional[list[str]] = Field(default=UNSET, alias="NotificationARNs")
    """The Amazon SNS topic ARNs to publish stack related events. You can find your Amazon SNS topic ARNs using the
    Amazon SNS console or your Command Line Interface (CLI)."""

    capabilities: Optional[list[CapabilityOrStr]] = Field(default=UNSET, alias="Capabilities")
    """In some cases, you must explicitly acknowledge that your stack template contains certain capabilities in order
    for CloudFormation to create the stack. CAPABILITY_IAM and CAPABILITY_NAMED_IAM Some stack templates might include
    resources that can affect permissions in your Amazon Web Services account; for example, by creating new IAM users.
    For those stacks, you must explicitly acknowledge this by specifying one of these capabilities. The following IAM
    resources require you to specify either the CAPABILITY_IAM or CAPABILITY_NAMED_IAM capability. If you have IAM
    resources, you can specify either"""

    resource_types: Optional[list[str]] = Field(default=UNSET, alias="ResourceTypes")
    """Specifies which resource types you can work with, such as AWS::EC2::Instance or Custom::MyCustomInstance. If the
    list of resource types doesn't include a resource that you're creating, the stack creation fails. By default,
    CloudFormation grants permissions to all resource types. IAM uses this parameter for CloudFormation-specific
    condition keys in IAM policies. For more information, see Control CloudFormation access with Identity and Access
    Management. Only one of the Capabilities and ResourceType parameters can be specified."""

    role_arn: Optional[str] = Field(default=UNSET, alias="RoleARN")
    """The Amazon Resource Name (ARN) of an IAM role that CloudFormation assumes to create the stack. CloudFormation
    uses the role's credentials to make calls on your behalf. CloudFormation always uses this role for all future
    operations on the stack. Provided that users have permission to operate on the stack, CloudFormation uses this role
    even if the users don't have permission to pass it. Ensure that the role grants least privilege. If you don't
    specify a value, CloudFormation uses the role that was previously associated with the stack. If no role is
    available, CloudFormation uses a temporary sess"""

    on_failure: Optional[OnFailureOrStr] = Field(default=UNSET, alias="OnFailure")
    """Determines what action will be taken if stack creation fails. This must be one of: DO_NOTHING, ROLLBACK, or
    DELETE. You can specify either OnFailure or DisableRollback, but not both. Although the default setting is ROLLBACK,
    there is one exception. This exception occurs when a StackSet attempts to deploy a stack instance and the stack
    instance fails to create successfully. In this case, the CreateStack call overrides the default setting and sets the
    value of OnFailure to DELETE. Default: ROLLBACK"""

    stack_policy_body: Optional[str] = Field(default=UNSET, alias="StackPolicyBody")
    """Structure that contains the stack policy body. For more information, see Prevent updates to stack resources in
    the CloudFormation User Guide. You can specify either the StackPolicyBody or the StackPolicyURL parameter, but not
    both."""

    stack_policy_url: Optional[str] = Field(default=UNSET, alias="StackPolicyURL")
    """Location of a file that contains the stack policy. The URL must point to a policy (maximum size: 16 KB) located
    in an S3 bucket in the same Region as the stack. The location for an Amazon S3 bucket must start with https://. URLs
    from S3 static websites are not supported. You can specify either the StackPolicyBody or the StackPolicyURL
    parameter, but not both."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """Key-value pairs to associate with this stack. CloudFormation also propagates these tags to the resources created
    in the stack. A maximum number of 50 tags can be specified."""

    client_request_token: Optional[str] = Field(default=UNSET, alias="ClientRequestToken")
    """A unique identifier for this CreateStack request. Specify this token if you plan to retry requests so that
    CloudFormation knows that you're not attempting to create a stack with the same name. You might retry CreateStack
    requests to ensure that CloudFormation successfully received them. All events initiated by a given stack operation
    are assigned the same client request token, which you can use to track operations. For example, if you execute a
    CreateStack operation with the token token1, then all the StackEvents generated by that operation will have
    ClientRequestToken set as token1. In the co"""

    enable_termination_protection: Optional[bool] = Field(default=UNSET, alias="EnableTerminationProtection")
    """Whether to enable termination protection on the specified stack. If a user attempts to delete a stack with
    termination protection enabled, the operation fails and the stack remains unchanged. For more information, see
    Protect CloudFormation stacks from being deleted in the CloudFormation User Guide. Termination protection is
    deactivated on stacks by default. For nested stacks, termination protection is set on the root stack and can't be
    changed directly on the nested stack."""

    retain_except_on_create: Optional[bool] = Field(default=UNSET, alias="RetainExceptOnCreate")
    """When set to true, newly created resources are deleted when the operation rolls back. This includes newly created
    resources marked with a deletion policy of Retain. Default: false"""

    deployment_config: Optional[DeploymentConfig] = Field(default=UNSET, alias="DeploymentConfig")
    disable_validation: Optional[bool] = Field(default=UNSET, alias="DisableValidation")
    """Set to true to disable pre-deployment validations in changeset or stack operations. Default: false"""


class ActionCreateStackRequestDict(TypedDict):
    action: Literal["CreateStack"]
    version: Literal["2010-05-15"]
    stack_name: str
    template_body: NotRequired[str]
    template_url: NotRequired[str]
    parameters: NotRequired[list[ParameterDict]]
    disable_rollback: NotRequired[bool]
    rollback_configuration: NotRequired[RollbackConfigurationDict]
    timeout_in_minutes: NotRequired[int]
    notification_arns: NotRequired[list[str]]
    capabilities: NotRequired[list[CapabilityOrStr]]
    resource_types: NotRequired[list[str]]
    role_arn: NotRequired[str]
    on_failure: NotRequired[OnFailureOrStr]
    stack_policy_body: NotRequired[str]
    stack_policy_url: NotRequired[str]
    tags: NotRequired[list[TagModelDict]]
    client_request_token: NotRequired[str]
    enable_termination_protection: NotRequired[bool]
    retain_except_on_create: NotRequired[bool]
    deployment_config: NotRequired[DeploymentConfigDict]
    disable_validation: NotRequired[bool]
