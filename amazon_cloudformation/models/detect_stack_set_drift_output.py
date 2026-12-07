from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DetectStackSetDriftOutput(SdkBaseModel):
    operation_id: Optional[str] = Field(default=UNSET, alias="OperationId")
    """The ID of the drift detection StackSet operation. You can use this operation ID with DescribeStackSetOperation to
    monitor the progress of the drift detection operation."""


class DetectStackSetDriftOutputDict(TypedDict):
    operation_id: NotRequired[str]
