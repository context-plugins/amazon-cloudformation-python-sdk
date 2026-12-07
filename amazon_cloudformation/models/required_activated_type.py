from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RequiredActivatedType(SdkBaseModel):
    type_name_alias: Optional[str] = Field(default=UNSET, alias="TypeNameAlias")
    """An alias assigned to the public extension, in this account and Region. If you specify an alias for the extension,
    CloudFormation treats the alias as the extension type name within this account and Region. You must use the alias to
    refer to the extension in your templates, API calls, and CloudFormation console."""

    original_type_name: Optional[str] = Field(default=UNSET, alias="OriginalTypeName")
    """The type name of the public extension. If you specified a TypeNameAlias when enabling the extension in this
    account and Region, CloudFormation treats that alias as the extension's type name within the account and Region, not
    the type name of the public extension. For more information, see Use aliases to refer to extensions in the
    CloudFormation User Guide."""

    publisher_id: Optional[str] = Field(default=UNSET, alias="PublisherId")
    """The publisher ID of the extension publisher."""

    supported_major_versions: Optional[list[int]] = Field(default=UNSET, alias="SupportedMajorVersions")
    """A list of the major versions of the extension type that the macro supports."""


class RequiredActivatedTypeDict(TypedDict):
    type_name_alias: NotRequired[str]
    original_type_name: NotRequired[str]
    publisher_id: NotRequired[str]
    supported_major_versions: NotRequired[list[int]]
