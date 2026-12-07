from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AlreadyExistsExceptionError(SdkBaseModel):
    message: Optional[str] = Field(default=UNSET, alias="Message")


class AlreadyExistsExceptionErrorDict(TypedDict):
    message: NotRequired[str]
