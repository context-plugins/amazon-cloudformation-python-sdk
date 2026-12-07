from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .operation_event import OperationEvent, OperationEventDict


class DescribeEventsOutput(SdkBaseModel):
    operation_events: Optional[list[OperationEvent]] = Field(default=UNSET, alias="OperationEvents")
    """A list of operation events that match the specified criteria."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If the request doesn't return all the remaining results, NextToken is set to a token. To retrieve the next set of
    results, call DescribeEvents again and assign that token to the request object's NextToken parameter. If the request
    returns all results, NextToken is set to null."""


class DescribeEventsOutputDict(TypedDict):
    operation_events: NotRequired[list[OperationEventDict]]
    next_token: NotRequired[str]
