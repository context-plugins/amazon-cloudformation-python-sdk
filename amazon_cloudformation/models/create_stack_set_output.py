from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateStackSetOutput(SdkBaseModel):
    stack_set_id: Optional[str] = Field(default=UNSET, alias="StackSetId")
    """The ID of the StackSet that you're creating."""


class CreateStackSetOutputDict(TypedDict):
    stack_set_id: NotRequired[str]
