from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .stack_set_operation_result_summary import StackSetOperationResultSummary, StackSetOperationResultSummaryDict


class ListStackSetOperationResultsOutput(SdkBaseModel):
    summaries: Optional[list[StackSetOperationResultSummary]] = Field(default=UNSET, alias="Summaries")
    """A list of StackSetOperationResultSummary structures that contain information about the specified operation
    results, for accounts and Amazon Web Services Regions that are included in the operation."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If the request doesn't return all results, NextToken is set to a token. To retrieve the next set of results, call
    ListOperationResults again and assign that token to the request object's NextToken parameter. If there are no
    remaining results, NextToken is set to null."""


class ListStackSetOperationResultsOutputDict(TypedDict):
    summaries: NotRequired[list[StackSetOperationResultSummaryDict]]
    next_token: NotRequired[str]
