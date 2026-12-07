from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type_variant_tmbqal import TypeVariantTmbqalOrStr


class ActionPublishTypeRequest(SdkBaseModel):
    action: Literal["PublishType"] = Field(default="PublishType", alias="Action")
    version: Literal["2010-05-15"] = Field(default="2010-05-15", alias="Version")
    type_: Optional[TypeVariantTmbqalOrStr] = Field(default=UNSET, alias="Type")
    """The type of the extension. Conditional: You must specify Arn, or TypeName and Type."""

    arn: Optional[str] = Field(default=UNSET, alias="Arn")
    """The Amazon Resource Name (ARN) of the extension. Conditional: You must specify Arn, or TypeName and Type."""

    type_name: Optional[str] = Field(default=UNSET, alias="TypeName")
    """The name of the extension. Conditional: You must specify Arn, or TypeName and Type."""

    public_version_number: Optional[str] = Field(default=UNSET, alias="PublicVersionNumber")
    """The version number to assign to this version of the extension. Use the following format, and adhere to semantic
    versioning when assigning a version number to your extension: MAJOR.MINOR.PATCH For more information, see Semantic
    Versioning 2.0.0. If you don't specify a version number, CloudFormation increments the version number by one minor
    version release. You cannot specify a version number the first time you publish a type. CloudFormation automatically
    sets the first version number to be 1.0.0."""


class ActionPublishTypeRequestDict(TypedDict):
    action: Literal["PublishType"]
    version: Literal["2010-05-15"]
    type_: NotRequired[TypeVariantTmbqalOrStr]
    arn: NotRequired[str]
    type_name: NotRequired[str]
    public_version_number: NotRequired[str]
