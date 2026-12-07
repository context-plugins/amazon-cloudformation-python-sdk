from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type_variant_hqnqrw import TypeVariantHqnqrwOrStr


class ActionDescribeTypeRequest(SdkBaseModel):
    action: Literal["DescribeType"] = Field(default="DescribeType", alias="Action")
    version: Literal["2010-05-15"] = Field(default="2010-05-15", alias="Version")
    type_: Optional[TypeVariantHqnqrwOrStr] = Field(default=UNSET, alias="Type")
    """The kind of extension. Conditional: You must specify either TypeName and Type, or Arn."""

    type_name: Optional[str] = Field(default=UNSET, alias="TypeName")
    """The name of the extension. Conditional: You must specify either TypeName and Type, or Arn."""

    arn: Optional[str] = Field(default=UNSET, alias="Arn")
    """The Amazon Resource Name (ARN) of the extension. Conditional: You must specify either TypeName and Type, or
    Arn."""

    version_id: Optional[str] = Field(default=UNSET, alias="VersionId")
    """The ID of a specific version of the extension. The version ID is the value at the end of the Amazon Resource Name
    (ARN) assigned to the extension version when it is registered. If you specify a VersionId, DescribeType returns
    information about that specific extension version. Otherwise, it returns information about the default extension
    version."""

    publisher_id: Optional[str] = Field(default=UNSET, alias="PublisherId")
    """The publisher ID of the extension publisher. Extensions provided by Amazon Web Services are not assigned a
    publisher ID."""

    public_version_number: Optional[str] = Field(default=UNSET, alias="PublicVersionNumber")
    """The version number of a public third-party extension."""


class ActionDescribeTypeRequestDict(TypedDict):
    action: Literal["DescribeType"]
    version: Literal["2010-05-15"]
    type_: NotRequired[TypeVariantHqnqrwOrStr]
    type_name: NotRequired[str]
    arn: NotRequired[str]
    version_id: NotRequired[str]
    publisher_id: NotRequired[str]
    public_version_number: NotRequired[str]
