from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .stack_instance import StackInstance, StackInstanceDict


class DescribeStackInstanceOutput(SdkBaseModel):
    stack_instance: Optional[StackInstance] = Field(default=UNSET, alias="StackInstance")


class DescribeStackInstanceOutputDict(TypedDict):
    stack_instance: NotRequired[StackInstanceDict]
