from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ActionDescribeStackResourceRequest(SdkBaseModel):
    action: Literal["DescribeStackResource"] = Field(default="DescribeStackResource", alias="Action")
    version: Literal["2010-05-15"] = Field(default="2010-05-15", alias="Version")
    stack_name: str = Field(alias="StackName")
    """The name or the unique stack ID that's associated with the stack, which aren't always interchangeable: Running
    stacks: You can specify either the stack's name or its unique stack ID. Deleted stacks: You must specify the unique
    stack ID."""

    logical_resource_id: str = Field(alias="LogicalResourceId")
    """The logical name of the resource as specified in the template."""


class ActionDescribeStackResourceRequestDict(TypedDict):
    action: Literal["DescribeStackResource"]
    version: Literal["2010-05-15"]
    stack_name: str
    logical_resource_id: str
