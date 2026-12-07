from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ImportStacksToStackSetOutput(SdkBaseModel):
    operation_id: Optional[str] = Field(default=UNSET, alias="OperationId")
    """The unique identifier for the StackSet operation."""


class ImportStacksToStackSetOutputDict(TypedDict):
    operation_id: NotRequired[str]
