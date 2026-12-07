from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type_variant_ccdvnp import TypeVariantCcdvnpOrStr


class ActionSetTypeConfigurationRequest(SdkBaseModel):
    action: Literal["SetTypeConfiguration"] = Field(default="SetTypeConfiguration", alias="Action")
    version: Literal["2010-05-15"] = Field(default="2010-05-15", alias="Version")
    type_arn: Optional[str] = Field(default=UNSET, alias="TypeArn")
    """The Amazon Resource Name (ARN) for the extension in this account and Region. For public extensions, this will be
    the ARN assigned when you call the ActivateType API operation in this account and Region. For private extensions,
    this will be the ARN assigned when you call the RegisterType API operation in this account and Region. Do not
    include the extension versions suffix at the end of the ARN. You can set the configuration for an extension, but not
    for a specific extension version."""

    configuration: str = Field(alias="Configuration")
    """The configuration data for the extension in this account and Region. The configuration data must be formatted as
    JSON and validate against the extension's schema returned in the Schema response element of DescribeType."""

    configuration_alias: Optional[str] = Field(default=UNSET, alias="ConfigurationAlias")
    """An alias by which to refer to this extension configuration data. Conditional: Specifying a configuration alias is
    required when setting a configuration for a resource type extension."""

    type_name: Optional[str] = Field(default=UNSET, alias="TypeName")
    """The name of the extension. Conditional: You must specify ConfigurationArn, or Type and TypeName."""

    type_: Optional[TypeVariantCcdvnpOrStr] = Field(default=UNSET, alias="Type")
    """The type of extension. Conditional: You must specify ConfigurationArn, or Type and TypeName."""


class ActionSetTypeConfigurationRequestDict(TypedDict):
    action: Literal["SetTypeConfiguration"]
    version: Literal["2010-05-15"]
    type_arn: NotRequired[str]
    configuration: str
    configuration_alias: NotRequired[str]
    type_name: NotRequired[str]
    type_: NotRequired[TypeVariantCcdvnpOrStr]
