from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class TagModel(SdkBaseModel):
    key: str = Field(alias="Key")
    """A string used to identify this tag. You can specify a maximum of 128 characters for a tag key. Tags owned by
    Amazon Web Services have the reserved prefix: aws:."""

    value: str = Field(alias="Value")
    """A string that contains the value for this tag. You can specify a maximum of 256 characters for a tag value."""


class TagModelDict(TypedDict):
    key: str
    value: str
