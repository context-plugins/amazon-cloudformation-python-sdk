from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UpdateStackSetOutput(SdkBaseModel):
    operation_id: Optional[str] = Field(default=UNSET, alias="OperationId")
    """The unique ID for this StackSet operation."""


class UpdateStackSetOutputDict(TypedDict):
    operation_id: NotRequired[str]
