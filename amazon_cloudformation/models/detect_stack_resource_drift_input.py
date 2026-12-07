from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DetectStackResourceDriftInput(SdkBaseModel):
    stack_name: str = Field(alias="StackName")
    """The name of the stack to which the resource belongs."""

    logical_resource_id: str = Field(alias="LogicalResourceId")
    """The logical name of the resource for which to return drift information."""


class DetectStackResourceDriftInputDict(TypedDict):
    stack_name: str
    logical_resource_id: str
