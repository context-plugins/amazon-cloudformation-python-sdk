from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionDetectStackDriftRequest(SdkBaseModel):
    action: Literal["DetectStackDrift"] = Field(default="DetectStackDrift", alias="Action")
    version: Literal["2010-05-15"] = Field(default="2010-05-15", alias="Version")
    stack_name: str = Field(alias="StackName")
    """The name of the stack for which you want to detect drift."""

    logical_resource_ids: Optional[list[str]] = Field(default=UNSET, alias="LogicalResourceIds")
    """The logical names of any resources you want to use as filters."""


class ActionDetectStackDriftRequestDict(TypedDict):
    action: Literal["DetectStackDrift"]
    version: Literal["2010-05-15"]
    stack_name: str
    logical_resource_ids: NotRequired[list[str]]
