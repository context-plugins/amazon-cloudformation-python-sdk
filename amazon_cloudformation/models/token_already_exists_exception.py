from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class TokenAlreadyExistsException(SdkBaseModel):
    message: Optional[str] = Field(default=UNSET, alias="Message")


class TokenAlreadyExistsExceptionDict(TypedDict):
    message: NotRequired[str]
