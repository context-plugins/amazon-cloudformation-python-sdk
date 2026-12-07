from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .event_filter import EventFilter, EventFilterDict


class DescribeEventsInput(SdkBaseModel):
    stack_name: Optional[str] = Field(default=UNSET, alias="StackName")
    """The name or unique stack ID for which you want to retrieve events. If you specified the name of a change set,
    specify the stack name or ID (ARN) of the change set you want to describe."""

    change_set_name: Optional[str] = Field(default=UNSET, alias="ChangeSetName")
    """The name or Amazon Resource Name (ARN) of the change set for which you want to retrieve events."""

    operation_id: Optional[str] = Field(default=UNSET, alias="OperationId")
    """The unique identifier of the operation for which you want to retrieve events."""

    filters: Optional[EventFilter] = Field(default=UNSET, alias="Filters")
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token for the next set of items to return. (You received this token from a previous call.)"""


class DescribeEventsInputDict(TypedDict):
    stack_name: NotRequired[str]
    change_set_name: NotRequired[str]
    operation_id: NotRequired[str]
    filters: NotRequired[EventFilterDict]
    next_token: NotRequired[str]
