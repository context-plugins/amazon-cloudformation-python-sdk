from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class TypeConfigurationNotFoundException(SdkBaseModel):
    message: Optional[str] = Field(default=UNSET, alias="Message")
    """A message with details about the error that occurred."""


class TypeConfigurationNotFoundExceptionDict(TypedDict):
    message: NotRequired[str]
