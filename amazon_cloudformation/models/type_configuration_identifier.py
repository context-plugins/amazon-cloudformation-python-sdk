from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type_type_configuration_identifier import TypeTypeConfigurationIdentifierOrStr


class TypeConfigurationIdentifier(SdkBaseModel):
    type_arn: Optional[str] = Field(default=UNSET, alias="TypeArn")
    """The ARN for the extension, in this account and Region. For public extensions, this will be the ARN assigned when
    you call the ActivateType API operation in this account and Region. For private extensions, this will be the ARN
    assigned when you call the RegisterType API operation in this account and Region."""

    type_configuration_alias: Optional[str] = Field(default=UNSET, alias="TypeConfigurationAlias")
    """The alias specified for this configuration, if one was specified when the configuration was set."""

    type_configuration_arn: Optional[str] = Field(default=UNSET, alias="TypeConfigurationArn")
    """The ARN for the configuration, in this account and Region."""

    type_: Optional[TypeTypeConfigurationIdentifierOrStr] = Field(default=UNSET, alias="Type")
    """The type of extension."""

    type_name: Optional[str] = Field(default=UNSET, alias="TypeName")
    """The name of the extension type to which this configuration applies."""


class TypeConfigurationIdentifierDict(TypedDict):
    type_arn: NotRequired[str]
    type_configuration_alias: NotRequired[str]
    type_configuration_arn: NotRequired[str]
    type_: NotRequired[TypeTypeConfigurationIdentifierOrStr]
    type_name: NotRequired[str]
