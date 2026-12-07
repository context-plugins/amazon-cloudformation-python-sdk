from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .stack_refactor_summary import StackRefactorSummary, StackRefactorSummaryDict


class ListStackRefactorsOutput(SdkBaseModel):
    stack_refactor_summaries: list[StackRefactorSummary] = Field(alias="StackRefactorSummaries")
    """Provides a summary of a stack refactor, including the following: StackRefactorId Status StatusReason
    ExecutionStatus ExecutionStatusReason Description"""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If the request doesn't return all the remaining results, NextToken is set to a token. To retrieve the next set of
    results, call this action again and assign that token to the request object's NextToken parameter. If the request
    returns all results, NextToken is set to null."""


class ListStackRefactorsOutputDict(TypedDict):
    stack_refactor_summaries: list[StackRefactorSummaryDict]
    next_token: NotRequired[str]
