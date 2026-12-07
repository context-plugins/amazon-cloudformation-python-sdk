from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.publisher_identity import PublisherIdentityOrStr
from .enums.type_variant_zxrhxo import TypeVariantZxrhxoOrStr


class TypeSummary(SdkBaseModel):
    type_: Optional[TypeVariantZxrhxoOrStr] = Field(default=UNSET, alias="Type")
    """The kind of extension."""

    type_name: Optional[str] = Field(default=UNSET, alias="TypeName")
    """The name of the extension. If you specified a TypeNameAlias when you call the ActivateType API operation in your
    account and Region, CloudFormation considers that alias as the type name."""

    default_version_id: Optional[str] = Field(default=UNSET, alias="DefaultVersionId")
    """The ID of the default version of the extension. The default version is used when the extension version isn't
    specified. This applies only to private extensions you have registered in your account. For public extensions, both
    those provided by Amazon and published by third parties, CloudFormation returns null. For more information, see
    RegisterType. To set the default version of an extension, use SetTypeDefaultVersion."""

    type_arn: Optional[str] = Field(default=UNSET, alias="TypeArn")
    """The ARN of the extension."""

    last_updated: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastUpdated")
    """When the specified extension version was registered. This applies only to: Private extensions you have registered
    in your account. For more information, see RegisterType. Public extensions you have activated in your account with
    auto-update specified. For more information, see ActivateType. For all other extension types, CloudFormation returns
    null."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description of the extension."""

    publisher_id: Optional[str] = Field(default=UNSET, alias="PublisherId")
    """The ID of the extension publisher, if the extension is published by a third party. Extensions published by Amazon
    don't return a publisher ID."""

    original_type_name: Optional[str] = Field(default=UNSET, alias="OriginalTypeName")
    """For public extensions that have been activated for this account and Region, the type name of the public
    extension. If you specified a TypeNameAlias when enabling the extension in this account and Region, CloudFormation
    treats that alias as the extension's type name within the account and Region, not the type name of the public
    extension. For more information, see Use aliases to refer to extensions in the CloudFormation User Guide."""

    public_version_number: Optional[str] = Field(default=UNSET, alias="PublicVersionNumber")
    """For public extensions that have been activated for this account and Region, the version of the public extension
    to be used for CloudFormation operations in this account and Region. How you specified AutoUpdate when enabling the
    extension affects whether CloudFormation automatically updates the extension in this account and Region when a new
    version is released. For more information, see Automatically use new versions of extensions in the CloudFormation
    User Guide."""

    latest_public_version: Optional[str] = Field(default=UNSET, alias="LatestPublicVersion")
    """For public extensions that have been activated for this account and Region, the latest version of the public
    extension that is available. For any extensions other than activated third-party extensions, CloudFormation returns
    null. How you specified AutoUpdate when enabling the extension affects whether CloudFormation automatically updates
    the extension in this account and Region when a new version is released. For more information, see Automatically use
    new versions of extensions in the CloudFormation User Guide."""

    publisher_identity: Optional[PublisherIdentityOrStr] = Field(default=UNSET, alias="PublisherIdentity")
    """The service used to verify the publisher identity. For more information, see Publishing extensions to make them
    available for public use in the CloudFormation Command Line Interface (CLI) User Guide."""

    publisher_name: Optional[str] = Field(default=UNSET, alias="PublisherName")
    """The publisher name, as defined in the public profile for that publisher in the service used to verify the
    publisher identity."""

    is_activated: Optional[bool] = Field(default=UNSET, alias="IsActivated")
    """Whether the extension is activated for this account and Region. This applies only to third-party public
    extensions. Extensions published by Amazon are activated by default."""


class TypeSummaryDict(TypedDict):
    type_: NotRequired[TypeVariantZxrhxoOrStr]
    type_name: NotRequired[str]
    default_version_id: NotRequired[str]
    type_arn: NotRequired[str]
    last_updated: NotRequired[RFC3339DateTime]
    description: NotRequired[str]
    publisher_id: NotRequired[str]
    original_type_name: NotRequired[str]
    public_version_number: NotRequired[str]
    latest_public_version: NotRequired[str]
    publisher_identity: NotRequired[PublisherIdentityOrStr]
    publisher_name: NotRequired[str]
    is_activated: NotRequired[bool]
