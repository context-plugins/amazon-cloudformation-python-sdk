from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateChangeSetOutput(SdkBaseModel):
    id: Optional[str] = Field(default=UNSET, alias="Id")
    """The Amazon Resource Name (ARN) of the change set."""

    stack_id: Optional[str] = Field(default=UNSET, alias="StackId")
    """The unique ID of the stack."""


class CreateChangeSetOutputDict(TypedDict):
    id: NotRequired[str]
    stack_id: NotRequired[str]
