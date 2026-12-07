from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .type_version_summary import TypeVersionSummary, TypeVersionSummaryDict


class ListTypeVersionsOutput(SdkBaseModel):
    type_version_summaries: Optional[list[TypeVersionSummary]] = Field(default=UNSET, alias="TypeVersionSummaries")
    """A list of TypeVersionSummary structures that contain information about the specified extension's versions."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If the request doesn't return all of the remaining results, NextToken is set to a token. To retrieve the next set
    of results, call this action again and assign that token to the request object's NextToken parameter. If the request
    returns all results, NextToken is set to null."""


class ListTypeVersionsOutputDict(TypedDict):
    type_version_summaries: NotRequired[list[TypeVersionSummaryDict]]
    next_token: NotRequired[str]
