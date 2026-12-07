from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UpdateStackInstancesOutput(SdkBaseModel):
    operation_id: Optional[str] = Field(default=UNSET, alias="OperationId")
    """The unique identifier for this StackSet operation."""


class UpdateStackInstancesOutputDict(TypedDict):
    operation_id: NotRequired[str]
