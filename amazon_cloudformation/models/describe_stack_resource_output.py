from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .stack_resource_detail import StackResourceDetail, StackResourceDetailDict


class DescribeStackResourceOutput(SdkBaseModel):
    stack_resource_detail: Optional[StackResourceDetail] = Field(default=UNSET, alias="StackResourceDetail")


class DescribeStackResourceOutputDict(TypedDict):
    stack_resource_detail: NotRequired[StackResourceDetailDict]
