from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .stack_resource import StackResource, StackResourceDict


class DescribeStackResourcesOutput(SdkBaseModel):
    stack_resources: Optional[list[StackResource]] = Field(default=UNSET, alias="StackResources")
    """A list of StackResource structures."""


class DescribeStackResourcesOutputDict(TypedDict):
    stack_resources: NotRequired[list[StackResourceDict]]
