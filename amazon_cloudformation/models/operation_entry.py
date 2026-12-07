from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.operation_type import OperationTypeOrStr


class OperationEntry(SdkBaseModel):
    operation_type: Optional[OperationTypeOrStr] = Field(default=UNSET, alias="OperationType")
    """The type of operation."""

    operation_id: Optional[str] = Field(default=UNSET, alias="OperationId")
    """The unique identifier for the operation."""


class OperationEntryDict(TypedDict):
    operation_type: NotRequired[OperationTypeOrStr]
    operation_id: NotRequired[str]
