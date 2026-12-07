from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class TypeConfigurationDetails(SdkBaseModel):
    arn: Optional[str] = Field(default=UNSET, alias="Arn")
    """The ARN for the configuration data, in this account and Region."""

    alias: Optional[str] = Field(default=UNSET, alias="Alias")
    """The alias specified for this configuration, if one was specified when the configuration was set."""

    configuration: Optional[str] = Field(default=UNSET, alias="Configuration")
    """A JSON string specifying the configuration data for the extension, in this account and Region. If a configuration
    hasn't been set for a specified extension, CloudFormation returns {}."""

    last_updated: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastUpdated")
    """When the configuration data was last updated for this extension. If a configuration hasn't been set for a
    specified extension, CloudFormation returns null."""

    type_arn: Optional[str] = Field(default=UNSET, alias="TypeArn")
    """The ARN for the extension, in this account and Region. For public extensions, this will be the ARN assigned when
    you call the ActivateType API operation in this account and Region. For private extensions, this will be the ARN
    assigned when you call the RegisterType API operation in this account and Region."""

    type_name: Optional[str] = Field(default=UNSET, alias="TypeName")
    """The name of the extension."""

    is_default_configuration: Optional[bool] = Field(default=UNSET, alias="IsDefaultConfiguration")
    """Whether this configuration data is the default configuration for the extension."""


class TypeConfigurationDetailsDict(TypedDict):
    arn: NotRequired[str]
    alias: NotRequired[str]
    configuration: NotRequired[str]
    last_updated: NotRequired[RFC3339DateTime]
    type_arn: NotRequired[str]
    type_name: NotRequired[str]
    is_default_configuration: NotRequired[bool]
