from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.type_type_version_summary import TypeTypeVersionSummaryOrStr


class TypeVersionSummary(SdkBaseModel):
    type_: Optional[TypeTypeVersionSummaryOrStr] = Field(default=UNSET, alias="Type")
    """The kind of extension."""

    type_name: Optional[str] = Field(default=UNSET, alias="TypeName")
    """The name of the extension."""

    version_id: Optional[str] = Field(default=UNSET, alias="VersionId")
    """The ID of a specific version of the extension. The version ID is the value at the end of the ARN assigned to the
    extension version when it's registered."""

    is_default_version: Optional[bool] = Field(default=UNSET, alias="IsDefaultVersion")
    """Whether the specified extension version is set as the default version. This applies only to private extensions
    you have registered in your account, and extensions published by Amazon. For public third-party extensions,
    CloudFormation returns null."""

    arn: Optional[str] = Field(default=UNSET, alias="Arn")
    """The ARN of the extension version."""

    time_created: Optional[RFC3339DateTime] = Field(default=UNSET, alias="TimeCreated")
    """When the version was registered."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description of the extension version."""

    public_version_number: Optional[str] = Field(default=UNSET, alias="PublicVersionNumber")
    """For public extensions that have been activated for this account and Region, the version of the public extension
    to be used for CloudFormation operations in this account and Region. For any extensions other than activated
    third-party extensions, CloudFormation returns null. How you specified AutoUpdate when enabling the extension
    affects whether CloudFormation automatically updates the extension in this account and Region when a new version is
    released. For more information, see Automatically use new versions of extensions in the CloudFormation User
    Guide."""


class TypeVersionSummaryDict(TypedDict):
    type_: NotRequired[TypeTypeVersionSummaryOrStr]
    type_name: NotRequired[str]
    version_id: NotRequired[str]
    is_default_version: NotRequired[bool]
    arn: NotRequired[str]
    time_created: NotRequired[RFC3339DateTime]
    description: NotRequired[str]
    public_version_number: NotRequired[str]
