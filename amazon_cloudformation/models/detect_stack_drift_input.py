from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DetectStackDriftInput(SdkBaseModel):
    stack_name: str = Field(alias="StackName")
    """The name of the stack for which you want to detect drift."""

    logical_resource_ids: Optional[list[str]] = Field(default=UNSET, alias="LogicalResourceIds")
    """The logical names of any resources you want to use as filters."""


class DetectStackDriftInputDict(TypedDict):
    stack_name: str
    logical_resource_ids: NotRequired[list[str]]
