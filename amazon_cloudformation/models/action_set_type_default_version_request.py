from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type_variant_hqnqrw import TypeVariantHqnqrwOrStr


class ActionSetTypeDefaultVersionRequest(SdkBaseModel):
    action: Literal["SetTypeDefaultVersion"] = Field(default="SetTypeDefaultVersion", alias="Action")
    version: Literal["2010-05-15"] = Field(default="2010-05-15", alias="Version")
    arn: Optional[str] = Field(default=UNSET, alias="Arn")
    """The Amazon Resource Name (ARN) of the extension for which you want version summary information. Conditional: You
    must specify either TypeName and Type, or Arn."""

    type_: Optional[TypeVariantHqnqrwOrStr] = Field(default=UNSET, alias="Type")
    """The kind of extension. Conditional: You must specify either TypeName and Type, or Arn."""

    type_name: Optional[str] = Field(default=UNSET, alias="TypeName")
    """The name of the extension. Conditional: You must specify either TypeName and Type, or Arn."""

    version_id: Optional[str] = Field(default=UNSET, alias="VersionId")
    """The ID of a specific version of the extension. The version ID is the value at the end of the Amazon Resource Name
    (ARN) assigned to the extension version when it is registered."""


class ActionSetTypeDefaultVersionRequestDict(TypedDict):
    action: Literal["SetTypeDefaultVersion"]
    version: Literal["2010-05-15"]
    arn: NotRequired[str]
    type_: NotRequired[TypeVariantHqnqrwOrStr]
    type_name: NotRequired[str]
    version_id: NotRequired[str]
