from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.deprecated_status_aws_cloud_formation_type_api import DeprecatedStatusAwsCloudFormationTypeApiOrStr
from .enums.provisioning_type import ProvisioningTypeOrStr
from .enums.type_tests_status import TypeTestsStatusOrStr
from .enums.type_variant_zxrhxo import TypeVariantZxrhxoOrStr
from .enums.visibility import VisibilityOrStr
from .logging_config import LoggingConfig, LoggingConfigDict
from .required_activated_type import RequiredActivatedType, RequiredActivatedTypeDict


class DescribeTypeOutput(SdkBaseModel):
    arn: Optional[str] = Field(default=UNSET, alias="Arn")
    """The Amazon Resource Name (ARN) of the extension."""

    type_: Optional[TypeVariantZxrhxoOrStr] = Field(default=UNSET, alias="Type")
    """The kind of extension."""

    type_name: Optional[str] = Field(default=UNSET, alias="TypeName")
    """The name of the extension. If the extension is a public third-party type you have activated with a type name
    alias, CloudFormation returns the type name alias. For more information, see ActivateType."""

    default_version_id: Optional[str] = Field(default=UNSET, alias="DefaultVersionId")
    """The ID of the default version of the extension. The default version is used when the extension version isn't
    specified. This applies only to private extensions you have registered in your account. For public extensions, both
    those provided by Amazon Web Services and published by third parties, CloudFormation returns null. For more
    information, see RegisterType. To set the default version of an extension, use SetTypeDefaultVersion."""

    is_default_version: Optional[bool] = Field(default=UNSET, alias="IsDefaultVersion")
    """Whether the specified extension version is set as the default version. This applies only to private extensions
    you have registered in your account, and extensions published by Amazon Web Services. For public third-party
    extensions, whether they are activated in your account, CloudFormation returns null."""

    type_tests_status: Optional[TypeTestsStatusOrStr] = Field(default=UNSET, alias="TypeTestsStatus")
    """The contract test status of the registered extension version. To return the extension test status of a specific
    extension version, you must specify VersionId. This applies only to registered private extension versions.
    CloudFormation doesn't return this information for public extensions, whether they are activated in your account.
    PASSED: The extension has passed all its contract tests. An extension must have a test status of PASSED before it
    can be published. For more information, see Publishing extensions to make them available for public use in the
    CloudFormation Command Line Interface (CLI"""

    type_tests_status_description: Optional[str] = Field(default=UNSET, alias="TypeTestsStatusDescription")
    """The description of the test status. To return the extension test status of a specific extension version, you must
    specify VersionId. This applies only to registered private extension versions. CloudFormation doesn't return this
    information for public extensions, whether they are activated in your account."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description of the extension."""

    schema_value: Optional[str] = Field(default=UNSET, alias="Schema")
    """The schema that defines the extension. For more information, see Resource type schema in the CloudFormation
    Command Line Interface (CLI) User Guide and the CloudFormation Hooks User Guide."""

    provisioning_type: Optional[ProvisioningTypeOrStr] = Field(default=UNSET, alias="ProvisioningType")
    """For resource type extensions, the provisioning behavior of the resource type. CloudFormation determines the
    provisioning type during registration, based on the types of handlers in the schema handler package submitted. Valid
    values include: FULLY_MUTABLE: The resource type includes an update handler to process updates to the type during
    stack update operations. IMMUTABLE: The resource type doesn't include an update handler, so the type can't be
    updated and must instead be replaced during stack update operations. NON_PROVISIONABLE: The resource type doesn't
    include all the following handlers, a"""

    deprecated_status: Optional[DeprecatedStatusAwsCloudFormationTypeApiOrStr] = Field(
        default=UNSET, alias="DeprecatedStatus"
    )
    """The deprecation status of the extension version. Valid values include: LIVE: The extension is activated or
    registered and can be used in CloudFormation operations, dependent on its provisioning behavior and visibility
    scope. DEPRECATED: The extension has been deactivated or deregistered and can no longer be used in CloudFormation
    operations. For public third-party extensions, CloudFormation returns null."""

    logging_config: Optional[LoggingConfig] = Field(default=UNSET, alias="LoggingConfig")
    required_activated_types: Optional[list[RequiredActivatedType]] = Field(
        default=UNSET, alias="RequiredActivatedTypes"
    )
    """For extensions that are modules, the public third-party extensions that must be activated in your account in
    order for the module itself to be activated."""

    execution_role_arn: Optional[str] = Field(default=UNSET, alias="ExecutionRoleArn")
    """The Amazon Resource Name (ARN) of the IAM execution role used to register the extension. This applies only to
    private extensions you have registered in your account. For more information, see RegisterType. If the registered
    extension calls any Amazon Web Services APIs, you must create an IAM execution role that includes the necessary
    permissions to call those Amazon Web Services APIs, and provision that execution role in your account.
    CloudFormation then assumes that execution role to provide your extension with the appropriate credentials."""

    visibility: Optional[VisibilityOrStr] = Field(default=UNSET, alias="Visibility")
    """The scope at which the extension is visible and usable in CloudFormation operations. Valid values include:
    PRIVATE: The extension is only visible and usable within the account in which it is registered. CloudFormation marks
    any extensions you register as PRIVATE. PUBLIC: The extension is publicly visible and usable within any Amazon Web
    Services account."""

    source_url: Optional[str] = Field(default=UNSET, alias="SourceUrl")
    """The URL of the source code for the extension."""

    documentation_url: Optional[str] = Field(default=UNSET, alias="DocumentationUrl")
    """The URL of a page providing detailed documentation for this extension."""

    last_updated: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastUpdated")
    """When the specified extension version was registered. This applies only to: Private extensions you have registered
    in your account. For more information, see RegisterType. Public extensions you have activated in your account with
    auto-update specified. For more information, see ActivateType."""

    time_created: Optional[RFC3339DateTime] = Field(default=UNSET, alias="TimeCreated")
    """When the specified private extension version was registered or activated in your account."""

    configuration_schema: Optional[str] = Field(default=UNSET, alias="ConfigurationSchema")
    """A JSON string that represent the current configuration data for the extension in this account and Region. To set
    the configuration data for an extension, use SetTypeConfiguration."""

    publisher_id: Optional[str] = Field(default=UNSET, alias="PublisherId")
    """The publisher ID of the extension publisher. This applies only to public third-party extensions. For private
    registered extensions, and extensions provided by Amazon Web Services, CloudFormation returns null."""

    original_type_name: Optional[str] = Field(default=UNSET, alias="OriginalTypeName")
    """For public extensions that have been activated for this account and Region, the type name of the public
    extension. If you specified a TypeNameAlias when enabling the extension in this account and Region, CloudFormation
    treats that alias as the extension's type name within the account and Region, not the type name of the public
    extension. For more information, see Use aliases to refer to extensions in the CloudFormation User Guide."""

    original_type_arn: Optional[str] = Field(default=UNSET, alias="OriginalTypeArn")
    """For public extensions that have been activated for this account and Region, the Amazon Resource Name (ARN) of the
    public extension."""

    public_version_number: Optional[str] = Field(default=UNSET, alias="PublicVersionNumber")
    """The version number of a public third-party extension. This applies only if you specify a public extension you
    have activated in your account, or specify a public extension without specifying a version. For all other
    extensions, CloudFormation returns null."""

    latest_public_version: Optional[str] = Field(default=UNSET, alias="LatestPublicVersion")
    """The latest version of a public extension that is available for use. This only applies if you specify a public
    extension, and you don't specify a version. For all other requests, CloudFormation returns null."""

    is_activated: Optional[bool] = Field(default=UNSET, alias="IsActivated")
    """Whether the extension is activated in the account and Region. This only applies to public third-party extensions.
    For all other extensions, CloudFormation returns null."""

    auto_update: Optional[bool] = Field(default=UNSET, alias="AutoUpdate")
    """Whether CloudFormation automatically updates the extension in this account and Region when a new minor version is
    published by the extension publisher. Major versions released by the publisher must be manually updated. For more
    information, see Automatically use new versions of extensions in the CloudFormation User Guide."""


class DescribeTypeOutputDict(TypedDict):
    arn: NotRequired[str]
    type_: NotRequired[TypeVariantZxrhxoOrStr]
    type_name: NotRequired[str]
    default_version_id: NotRequired[str]
    is_default_version: NotRequired[bool]
    type_tests_status: NotRequired[TypeTestsStatusOrStr]
    type_tests_status_description: NotRequired[str]
    description: NotRequired[str]
    schema_value: NotRequired[str]
    provisioning_type: NotRequired[ProvisioningTypeOrStr]
    deprecated_status: NotRequired[DeprecatedStatusAwsCloudFormationTypeApiOrStr]
    logging_config: NotRequired[LoggingConfigDict]
    required_activated_types: NotRequired[list[RequiredActivatedTypeDict]]
    execution_role_arn: NotRequired[str]
    visibility: NotRequired[VisibilityOrStr]
    source_url: NotRequired[str]
    documentation_url: NotRequired[str]
    last_updated: NotRequired[RFC3339DateTime]
    time_created: NotRequired[RFC3339DateTime]
    configuration_schema: NotRequired[str]
    publisher_id: NotRequired[str]
    original_type_name: NotRequired[str]
    original_type_arn: NotRequired[str]
    public_version_number: NotRequired[str]
    latest_public_version: NotRequired[str]
    is_activated: NotRequired[bool]
    auto_update: NotRequired[bool]
