from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type import TypeOrStr
from .resource_change import ResourceChange, ResourceChangeDict


class Change(SdkBaseModel):
    type_: Optional[TypeOrStr] = Field(default=UNSET, alias="Type")
    """The type of entity that CloudFormation changes. Resource This change is for a resource."""

    hook_invocation_count: Optional[int] = Field(default=UNSET, alias="HookInvocationCount")
    """Is either null, if no Hooks invoke for the resource, or contains the number of Hooks that will invoke for the
    resource."""

    resource_change: Optional[ResourceChange] = Field(default=UNSET, alias="ResourceChange")


class ChangeDict(TypedDict):
    type_: NotRequired[TypeOrStr]
    hook_invocation_count: NotRequired[int]
    resource_change: NotRequired[ResourceChangeDict]
