from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .stack_set_summary import StackSetSummary, StackSetSummaryDict


class ListStackSetsOutput(SdkBaseModel):
    summaries: Optional[list[StackSetSummary]] = Field(default=UNSET, alias="Summaries")
    """A list of StackSetSummary structures that contain information about the user's StackSets."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If the request doesn't return all of the remaining results, NextToken is set to a token. To retrieve the next set
    of results, call ListStackInstances again and assign that token to the request object's NextToken parameter. If the
    request returns all results, NextToken is set to null."""


class ListStackSetsOutputDict(TypedDict):
    summaries: NotRequired[list[StackSetSummaryDict]]
    next_token: NotRequired[str]
