from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .stack_instance_summary import StackInstanceSummary, StackInstanceSummaryDict


class ListStackInstancesOutput(SdkBaseModel):
    summaries: Optional[list[StackInstanceSummary]] = Field(default=UNSET, alias="Summaries")
    """A list of StackInstanceSummary structures that contain information about the specified stack instances."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If the request doesn't return all the remaining results, NextToken is set to a token. To retrieve the next set of
    results, call ListStackInstances again and assign that token to the request object's NextToken parameter. If the
    request returns all results, NextToken is set to null."""


class ListStackInstancesOutputDict(TypedDict):
    summaries: NotRequired[list[StackInstanceSummaryDict]]
    next_token: NotRequired[str]
