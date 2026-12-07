from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .stack_set import StackSet, StackSetDict


class DescribeStackSetOutput(SdkBaseModel):
    stack_set: Optional[StackSet] = Field(default=UNSET, alias="StackSet")


class DescribeStackSetOutputDict(TypedDict):
    stack_set: NotRequired[StackSetDict]
