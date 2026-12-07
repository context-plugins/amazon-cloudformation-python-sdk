from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .stack_event import StackEvent, StackEventDict


class DescribeStackEventsOutput(SdkBaseModel):
    stack_events: Optional[list[StackEvent]] = Field(default=UNSET, alias="StackEvents")
    """A list of StackEvents structures."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If the output exceeds 1 MB in size, a string that identifies the next page of events. If no additional page
    exists, this value is null."""


class DescribeStackEventsOutputDict(TypedDict):
    stack_events: NotRequired[list[StackEventDict]]
    next_token: NotRequired[str]
