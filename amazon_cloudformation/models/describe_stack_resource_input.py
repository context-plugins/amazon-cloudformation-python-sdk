from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DescribeStackResourceInput(SdkBaseModel):
    stack_name: str = Field(alias="StackName")
    """The name or the unique stack ID that's associated with the stack, which aren't always interchangeable: Running
    stacks: You can specify either the stack's name or its unique stack ID. Deleted stacks: You must specify the unique
    stack ID."""

    logical_resource_id: str = Field(alias="LogicalResourceId")
    """The logical name of the resource as specified in the template."""


class DescribeStackResourceInputDict(TypedDict):
    stack_name: str
    logical_resource_id: str
