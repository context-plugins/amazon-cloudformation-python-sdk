from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class WarningProperty(SdkBaseModel):
    property_path: Optional[str] = Field(default=UNSET, alias="PropertyPath")
    """The path of the property. For example, if this is for the S3Bucket member of the Code property, the property path
    would be Code/S3Bucket."""

    required: Optional[bool] = Field(default=UNSET, alias="Required")
    """If true, the specified property is required."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description of the property from the resource provider schema."""


class WarningPropertyDict(TypedDict):
    property_path: NotRequired[str]
    required: NotRequired[bool]
    description: NotRequired[str]
