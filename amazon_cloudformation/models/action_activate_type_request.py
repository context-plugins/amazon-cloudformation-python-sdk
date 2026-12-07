from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type_aws_cloud_formation_operations_api import TypeAwsCloudFormationOperationsApiOrStr
from .enums.version_bump import VersionBumpOrStr
from .logging_config import LoggingConfig, LoggingConfigDict


class ActionActivateTypeRequest(SdkBaseModel):
    action: Literal["ActivateType"] = Field(default="ActivateType", alias="Action")
    version: Literal["2010-05-15"] = Field(default="2010-05-15", alias="Version")
    type_: Optional[TypeAwsCloudFormationOperationsApiOrStr] = Field(default=UNSET, alias="Type")
    """The extension type. Conditional: You must specify PublicTypeArn, or TypeName, Type, and PublisherId."""

    public_type_arn: Optional[str] = Field(default=UNSET, alias="PublicTypeArn")
    """The Amazon Resource Name (ARN) of the public extension. Conditional: You must specify PublicTypeArn, or TypeName,
    Type, and PublisherId."""

    publisher_id: Optional[str] = Field(default=UNSET, alias="PublisherId")
    """The ID of the extension publisher. Conditional: You must specify PublicTypeArn, or TypeName, Type, and
    PublisherId."""

    type_name: Optional[str] = Field(default=UNSET, alias="TypeName")
    """The name of the extension. Conditional: You must specify PublicTypeArn, or TypeName, Type, and PublisherId."""

    type_name_alias: Optional[str] = Field(default=UNSET, alias="TypeNameAlias")
    """An alias to assign to the public extension in this account and Region. If you specify an alias for the extension,
    CloudFormation treats the alias as the extension type name within this account and Region. You must use the alias to
    refer to the extension in your templates, API calls, and CloudFormation console. An extension alias must be unique
    within a given account and Region. You can activate the same public resource multiple times in the same account and
    Region, using different type name aliases."""

    auto_update: Optional[bool] = Field(default=UNSET, alias="AutoUpdate")
    """Whether to automatically update the extension in this account and Region when a new minor version is published by
    the extension publisher. Major versions released by the publisher must be manually updated. The default is true."""

    logging_config: Optional[LoggingConfig] = Field(default=UNSET, alias="LoggingConfig")
    execution_role_arn: Optional[str] = Field(default=UNSET, alias="ExecutionRoleArn")
    """The name of the IAM execution role to use to activate the extension."""

    version_bump: Optional[VersionBumpOrStr] = Field(default=UNSET, alias="VersionBump")
    """Manually updates a previously-activated type to a new major or minor version, if available. You can also use this
    parameter to update the value of AutoUpdate. MAJOR: CloudFormation updates the extension to the newest major
    version, if one is available. MINOR: CloudFormation updates the extension to the newest minor version, if one is
    available."""

    major_version: Optional[int] = Field(default=UNSET, alias="MajorVersion")
    """The major version of this extension you want to activate, if multiple major versions are available. The default
    is the latest major version. CloudFormation uses the latest available minor version of the major version selected.
    You can specify MajorVersion or VersionBump, but not both."""


class ActionActivateTypeRequestDict(TypedDict):
    action: Literal["ActivateType"]
    version: Literal["2010-05-15"]
    type_: NotRequired[TypeAwsCloudFormationOperationsApiOrStr]
    public_type_arn: NotRequired[str]
    publisher_id: NotRequired[str]
    type_name: NotRequired[str]
    type_name_alias: NotRequired[str]
    auto_update: NotRequired[bool]
    logging_config: NotRequired[LoggingConfigDict]
    execution_role_arn: NotRequired[str]
    version_bump: NotRequired[VersionBumpOrStr]
    major_version: NotRequired[int]
