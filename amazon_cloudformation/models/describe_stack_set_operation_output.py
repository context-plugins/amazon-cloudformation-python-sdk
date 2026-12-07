from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .stack_set_operation import StackSetOperation, StackSetOperationDict


class DescribeStackSetOperationOutput(SdkBaseModel):
    stack_set_operation: Optional[StackSetOperation] = Field(default=UNSET, alias="StackSetOperation")


class DescribeStackSetOperationOutputDict(TypedDict):
    stack_set_operation: NotRequired[StackSetOperationDict]
