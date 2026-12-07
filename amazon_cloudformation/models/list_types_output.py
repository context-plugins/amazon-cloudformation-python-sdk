from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .type_summary import TypeSummary, TypeSummaryDict


class ListTypesOutput(SdkBaseModel):
    type_summaries: Optional[list[TypeSummary]] = Field(default=UNSET, alias="TypeSummaries")
    """A list of TypeSummary structures that contain information about the specified extensions."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If the request doesn't return all the remaining results, NextToken is set to a token. To retrieve the next set of
    results, call this action again and assign that token to the request object's NextToken parameter. If the request
    returns all results, NextToken is set to null."""


class ListTypesOutputDict(TypedDict):
    type_summaries: NotRequired[list[TypeSummaryDict]]
    next_token: NotRequired[str]
