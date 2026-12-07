from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .template_summary import TemplateSummary, TemplateSummaryDict


class ListGeneratedTemplatesOutput(SdkBaseModel):
    summaries: Optional[list[TemplateSummary]] = Field(default=UNSET, alias="Summaries")
    """A list of summaries of the generated templates."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If the request doesn't return all the remaining results, NextToken is set to a token. To retrieve the next set of
    results, call ListGeneratedTemplates again and use that value for the NextToken parameter. If the request returns
    all results, NextToken is set to an empty string."""


class ListGeneratedTemplatesOutputDict(TypedDict):
    summaries: NotRequired[list[TemplateSummaryDict]]
    next_token: NotRequired[str]
