from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DescribeChangeSetHooksInput(SdkBaseModel):
    change_set_name: str = Field(alias="ChangeSetName")
    """The name or Amazon Resource Name (ARN) of the change set that you want to describe."""

    stack_name: Optional[str] = Field(default=UNSET, alias="StackName")
    """If you specified the name of a change set, specify the stack name or stack ID (ARN) of the change set you want to
    describe."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token for the next set of items to return. (You received this token from a previous call.)"""

    logical_resource_id: Optional[str] = Field(default=UNSET, alias="LogicalResourceId")
    """If specified, lists only the Hooks related to the specified LogicalResourceId."""


class DescribeChangeSetHooksInputDict(TypedDict):
    change_set_name: str
    stack_name: NotRequired[str]
    next_token: NotRequired[str]
    logical_resource_id: NotRequired[str]
