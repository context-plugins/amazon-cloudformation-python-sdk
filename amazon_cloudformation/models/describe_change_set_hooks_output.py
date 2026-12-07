from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .change_set_hook import ChangeSetHook, ChangeSetHookDict
from .enums.status_describe_change_set_hooks_output import StatusDescribeChangeSetHooksOutputOrStr


class DescribeChangeSetHooksOutput(SdkBaseModel):
    change_set_id: Optional[str] = Field(default=UNSET, alias="ChangeSetId")
    """The change set identifier (stack ID)."""

    change_set_name: Optional[str] = Field(default=UNSET, alias="ChangeSetName")
    """The change set name."""

    hooks: Optional[list[ChangeSetHook]] = Field(default=UNSET, alias="Hooks")
    """List of Hook objects."""

    status: Optional[StatusDescribeChangeSetHooksOutputOrStr] = Field(default=UNSET, alias="Status")
    """Provides the status of the change set Hook."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """Pagination token, null or empty if no more results."""

    stack_id: Optional[str] = Field(default=UNSET, alias="StackId")
    """The stack identifier (stack ID)."""

    stack_name: Optional[str] = Field(default=UNSET, alias="StackName")
    """The stack name."""


class DescribeChangeSetHooksOutputDict(TypedDict):
    change_set_id: NotRequired[str]
    change_set_name: NotRequired[str]
    hooks: NotRequired[list[ChangeSetHookDict]]
    status: NotRequired[StatusDescribeChangeSetHooksOutputOrStr]
    next_token: NotRequired[str]
    stack_id: NotRequired[str]
    stack_name: NotRequired[str]
