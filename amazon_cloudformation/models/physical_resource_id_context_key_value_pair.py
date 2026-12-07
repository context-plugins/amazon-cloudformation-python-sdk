from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class PhysicalResourceIdContextKeyValuePair(SdkBaseModel):
    key: str = Field(alias="Key")
    """The resource context key."""

    value: str = Field(alias="Value")
    """The resource context value."""


class PhysicalResourceIdContextKeyValuePairDict(TypedDict):
    key: str
    value: str
