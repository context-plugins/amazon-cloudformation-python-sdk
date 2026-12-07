from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DescribeStackEventsInput(SdkBaseModel):
    stack_name: str = Field(alias="StackName")
    """The name or the unique stack ID that's associated with the stack, which aren't always interchangeable: Running
    stacks: You can specify either the stack's name or its unique stack ID. Deleted stacks: You must specify the unique
    stack ID."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token for the next set of items to return. (You received this token from a previous call.)"""


class DescribeStackEventsInputDict(TypedDict):
    stack_name: str
    next_token: NotRequired[str]
