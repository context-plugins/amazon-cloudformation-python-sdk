from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .stack_resource_summary import StackResourceSummary, StackResourceSummaryDict


class ListStackResourcesOutput(SdkBaseModel):
    stack_resource_summaries: Optional[list[StackResourceSummary]] = Field(
        default=UNSET, alias="StackResourceSummaries"
    )
    """A list of StackResourceSummary structures."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If the output exceeds 1 MB, a string that identifies the next page of stack resources. If no additional page
    exists, this value is null."""


class ListStackResourcesOutputDict(TypedDict):
    stack_resource_summaries: NotRequired[list[StackResourceSummaryDict]]
    next_token: NotRequired[str]
