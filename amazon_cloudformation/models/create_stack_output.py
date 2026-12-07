from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateStackOutput(SdkBaseModel):
    stack_id: Optional[str] = Field(default=UNSET, alias="StackId")
    """Unique identifier of the stack."""

    operation_id: Optional[str] = Field(default=UNSET, alias="OperationId")
    """A unique identifier for this stack operation that can be used to track the operation's progress and events."""


class CreateStackOutputDict(TypedDict):
    stack_id: NotRequired[str]
    operation_id: NotRequired[str]
