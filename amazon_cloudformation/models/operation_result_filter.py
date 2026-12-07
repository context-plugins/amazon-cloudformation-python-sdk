from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.name import NameOrStr


class OperationResultFilter(SdkBaseModel):
    name: Optional[NameOrStr] = Field(default=UNSET, alias="Name")
    """The type of filter to apply."""

    values: Optional[str] = Field(default=UNSET, alias="Values")
    """The value to filter by."""


class OperationResultFilterDict(TypedDict):
    name: NotRequired[NameOrStr]
    values: NotRequired[str]
