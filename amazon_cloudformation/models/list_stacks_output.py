from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .stack_summary import StackSummary, StackSummaryDict


class ListStacksOutput(SdkBaseModel):
    stack_summaries: Optional[list[StackSummary]] = Field(default=UNSET, alias="StackSummaries")
    """A list of StackSummary structures that contains information about the specified stacks."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If the output exceeds 1 MB in size, a string that identifies the next page of stacks. If no additional page
    exists, this value is null."""


class ListStacksOutputDict(TypedDict):
    stack_summaries: NotRequired[list[StackSummaryDict]]
    next_token: NotRequired[str]
