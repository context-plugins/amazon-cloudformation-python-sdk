from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .deployment_config import DeploymentConfig, DeploymentConfigDict
from .enums.capability import CapabilityOrStr
from .enums.change_set_type import ChangeSetTypeOrStr
from .enums.deployment_mode import DeploymentModeOrStr
from .enums.on_stack_failure import OnStackFailureOrStr
from .parameter import Parameter, ParameterDict
from .resource_to_import import ResourceToImport, ResourceToImportDict
from .rollback_configuration import RollbackConfiguration, RollbackConfigurationDict
from .tag_model import TagModel, TagModelDict


class ActionCreateChangeSetRequest(SdkBaseModel):
    action: Literal["CreateChangeSet"] = Field(default="CreateChangeSet", alias="Action")
    version: Literal["2010-05-15"] = Field(default="2010-05-15", alias="Version")
    stack_name: str = Field(alias="StackName")
    """The name or the unique ID of the stack for which you are creating a change set. CloudFormation generates the
    change set by comparing this stack's information with the information that you submit, such as a modified template
    or different parameter input values."""

    template_body: Optional[str] = Field(default=UNSET, alias="TemplateBody")
    """A structure that contains the body of the revised template, with a minimum length of 1 byte and a maximum length
    of 51,200 bytes. CloudFormation generates the change set by comparing this template with the template of the stack
    that you specified. Conditional: You must specify only one of the following parameters: TemplateBody, TemplateURL,
    or set the UsePreviousTemplate to true."""

    template_url: Optional[str] = Field(default=UNSET, alias="TemplateURL")
    """The URL of the file that contains the revised template. The URL must point to a template (max size: 1 MB) that's
    located in an Amazon S3 bucket or a Systems Manager document. CloudFormation generates the change set by comparing
    this template with the stack that you specified. The location for an Amazon S3 bucket must start with https://. URLs
    from S3 static websites are not supported. Conditional: You must specify only one of the following parameters:
    TemplateBody, TemplateURL, or set the UsePreviousTemplate to true."""

    use_previous_template: Optional[bool] = Field(default=UNSET, alias="UsePreviousTemplate")
    """Whether to reuse the template that's associated with the stack to create the change set. When using templates
    with the AWS::LanguageExtensions transform, provide the template instead of using UsePreviousTemplate to ensure new
    parameter values and Systems Manager parameter updates are applied correctly. For more information, see
    AWS::LanguageExtensions transform. Conditional: You must specify only one of the following parameters: TemplateBody,
    TemplateURL, or set the UsePreviousTemplate to true."""

    parameters: Optional[list[Parameter]] = Field(default=UNSET, alias="Parameters")
    """A list of Parameter structures that specify input parameters for the change set. For more information, see the
    Parameter data type."""

    capabilities: Optional[list[CapabilityOrStr]] = Field(default=UNSET, alias="Capabilities")
    """In some cases, you must explicitly acknowledge that your stack template contains certain capabilities in order
    for CloudFormation to create the stack. CAPABILITY_IAM and CAPABILITY_NAMED_IAM Some stack templates might include
    resources that can affect permissions in your Amazon Web Services account, for example, by creating new IAM users.
    For those stacks, you must explicitly acknowledge this by specifying one of these capabilities. The following IAM
    resources require you to specify either the CAPABILITY_IAM or CAPABILITY_NAMED_IAM capability. If you have IAM
    resources, you can specify either"""

    resource_types: Optional[list[str]] = Field(default=UNSET, alias="ResourceTypes")
    """Specifies which resource types you can work with, such as AWS::EC2::Instance or Custom::MyCustomInstance. If the
    list of resource types doesn't include a resource type that you're updating, the stack update fails. By default,
    CloudFormation grants permissions to all resource types. IAM uses this parameter for condition keys in IAM policies
    for CloudFormation. For more information, see Control CloudFormation access with Identity and Access Management in
    the CloudFormation User Guide. Only one of the Capabilities and ResourceType parameters can be specified."""

    role_arn: Optional[str] = Field(default=UNSET, alias="RoleARN")
    """The Amazon Resource Name (ARN) of an IAM role that CloudFormation assumes when executing the change set.
    CloudFormation uses the role's credentials to make calls on your behalf. CloudFormation uses this role for all
    future operations on the stack. Provided that users have permission to operate on the stack, CloudFormation uses
    this role even if the users don't have permission to pass it. Ensure that the role grants least permission. If you
    don't specify a value, CloudFormation uses the role that was previously associated with the stack. If no role is
    available, CloudFormation uses a temporary"""

    rollback_configuration: Optional[RollbackConfiguration] = Field(default=UNSET, alias="RollbackConfiguration")
    notification_arns: Optional[list[str]] = Field(default=UNSET, alias="NotificationARNs")
    """The Amazon Resource Names (ARNs) of Amazon SNS topics that CloudFormation associates with the stack. To remove
    all associated notification topics, specify an empty list."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """Key-value pairs to associate with this stack. CloudFormation also propagates these tags to resources in the
    stack. You can specify a maximum of 50 tags."""

    change_set_name: str = Field(alias="ChangeSetName")
    """The name of the change set. The name must be unique among all change sets that are associated with the specified
    stack. A change set name can contain only alphanumeric, case sensitive characters, and hyphens. It must start with
    an alphabetical character and can't exceed 128 characters."""

    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """A unique identifier for this CreateChangeSet request. Specify this token if you plan to retry requests so that
    CloudFormation knows that you're not attempting to create another change set with the same name. You might retry
    CreateChangeSet requests to ensure that CloudFormation successfully received them."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description to help you identify this change set."""

    change_set_type: Optional[ChangeSetTypeOrStr] = Field(default=UNSET, alias="ChangeSetType")
    """The type of change set operation. To create a change set for a new stack, specify CREATE. To create a change set
    for an existing stack, specify UPDATE. To create a change set for an import operation, specify IMPORT. If you create
    a change set for a new stack, CloudFormation creates a stack with a unique stack ID, but no template or resources.
    The stack will be in the REVIEW_IN_PROGRESS state until you execute the change set. By default, CloudFormation
    specifies UPDATE. You can't use the UPDATE type to create a change set for a new stack or the CREATE type to create
    a change set for an existing"""

    resources_to_import: Optional[list[ResourceToImport]] = Field(default=UNSET, alias="ResourcesToImport")
    """The resources to import into your stack."""

    include_nested_stacks: Optional[bool] = Field(default=UNSET, alias="IncludeNestedStacks")
    """Creates a change set for the all nested stacks specified in the template. The default behavior of this action is
    set to False. To include nested sets in a change set, specify True."""

    on_stack_failure: Optional[OnStackFailureOrStr] = Field(default=UNSET, alias="OnStackFailure")
    """Determines what action will be taken if stack creation fails. If this parameter is specified, the DisableRollback
    parameter to the ExecuteChangeSet API operation must not be specified. This must be one of these values: DELETE -
    Deletes the change set if the stack creation fails. This is only valid when the ChangeSetType parameter is set to
    CREATE. If the deletion of the stack fails, the status of the stack is DELETE_FAILED. DO_NOTHING - if the stack
    creation fails, do nothing. This is equivalent to specifying true for the DisableRollback parameter to the
    ExecuteChangeSet API operation. ROLLBAC"""

    import_existing_resources: Optional[bool] = Field(default=UNSET, alias="ImportExistingResources")
    """Indicates if the change set auto-imports resources that already exist. For more information, see Import Amazon
    Web Services resources into a CloudFormation stack automatically in the CloudFormation User Guide. This parameter
    can only import resources that have custom names in templates. For more information, see name type in the
    CloudFormation User Guide. To import resources that do not accept custom names, such as EC2 instances, use the
    ResourcesToImport parameter instead."""

    deployment_mode: Optional[DeploymentModeOrStr] = Field(default=UNSET, alias="DeploymentMode")
    """Determines how CloudFormation handles configuration drift during deployment. REVERT_DRIFT – Creates a drift-aware
    change set that brings actual resource states in line with template definitions. Provides a three-way comparison
    between actual state, previous deployment state, and desired state. For more information, see Using drift-aware
    change sets in the CloudFormation User Guide."""

    deployment_config: Optional[DeploymentConfig] = Field(default=UNSET, alias="DeploymentConfig")
    disable_validation: Optional[bool] = Field(default=UNSET, alias="DisableValidation")
    """Set to true to disable pre-deployment validations in changeset or stack operations. Default: false"""


class ActionCreateChangeSetRequestDict(TypedDict):
    action: Literal["CreateChangeSet"]
    version: Literal["2010-05-15"]
    stack_name: str
    template_body: NotRequired[str]
    template_url: NotRequired[str]
    use_previous_template: NotRequired[bool]
    parameters: NotRequired[list[ParameterDict]]
    capabilities: NotRequired[list[CapabilityOrStr]]
    resource_types: NotRequired[list[str]]
    role_arn: NotRequired[str]
    rollback_configuration: NotRequired[RollbackConfigurationDict]
    notification_arns: NotRequired[list[str]]
    tags: NotRequired[list[TagModelDict]]
    change_set_name: str
    client_token: NotRequired[str]
    description: NotRequired[str]
    change_set_type: NotRequired[ChangeSetTypeOrStr]
    resources_to_import: NotRequired[list[ResourceToImportDict]]
    include_nested_stacks: NotRequired[bool]
    on_stack_failure: NotRequired[OnStackFailureOrStr]
    import_existing_resources: NotRequired[bool]
    deployment_mode: NotRequired[DeploymentModeOrStr]
    deployment_config: NotRequired[DeploymentConfigDict]
    disable_validation: NotRequired[bool]
