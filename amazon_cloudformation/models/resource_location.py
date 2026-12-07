from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ResourceLocation(SdkBaseModel):
    stack_name: str = Field(alias="StackName")
    """The name associated with the stack."""

    logical_resource_id: str = Field(alias="LogicalResourceId")
    """The logical name of the resource specified in the template."""


class ResourceLocationDict(TypedDict):
    stack_name: str
    logical_resource_id: str
