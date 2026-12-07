from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .change_set_summary import ChangeSetSummary, ChangeSetSummaryDict


class ListChangeSetsOutput(SdkBaseModel):
    summaries: Optional[list[ChangeSetSummary]] = Field(default=UNSET, alias="Summaries")
    """A list of ChangeSetSummary structures that provides the ID and status of each change set for the specified
    stack."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If the output exceeds 1 MB, a string that identifies the next page of change sets. If there is no additional
    page, this value is null."""


class ListChangeSetsOutputDict(TypedDict):
    summaries: NotRequired[list[ChangeSetSummaryDict]]
    next_token: NotRequired[str]
