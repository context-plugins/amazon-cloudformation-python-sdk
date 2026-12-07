from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .stack_set_operation_summary import StackSetOperationSummary, StackSetOperationSummaryDict


class ListStackSetOperationsOutput(SdkBaseModel):
    summaries: Optional[list[StackSetOperationSummary]] = Field(default=UNSET, alias="Summaries")
    """A list of StackSetOperationSummary structures that contain summary information about operations for the specified
    StackSet."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If the request doesn't return all results, NextToken is set to a token. To retrieve the next set of results, call
    ListOperationResults again and assign that token to the request object's NextToken parameter. If there are no
    remaining results, NextToken is set to null."""


class ListStackSetOperationsOutputDict(TypedDict):
    summaries: NotRequired[list[StackSetOperationSummaryDict]]
    next_token: NotRequired[str]
