from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ActionDetectStackResourceDriftRequest(SdkBaseModel):
    action: Literal["DetectStackResourceDrift"] = Field(default="DetectStackResourceDrift", alias="Action")
    version: Literal["2010-05-15"] = Field(default="2010-05-15", alias="Version")
    stack_name: str = Field(alias="StackName")
    """The name of the stack to which the resource belongs."""

    logical_resource_id: str = Field(alias="LogicalResourceId")
    """The logical name of the resource for which to return drift information."""


class ActionDetectStackResourceDriftRequestDict(TypedDict):
    action: Literal["DetectStackResourceDrift"]
    version: Literal["2010-05-15"]
    stack_name: str
    logical_resource_id: str
