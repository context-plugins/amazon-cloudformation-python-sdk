from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .stack_instance_resource_drifts_summary import (
    StackInstanceResourceDriftsSummary,
    StackInstanceResourceDriftsSummaryDict,
)


class ListStackInstanceResourceDriftsOutput(SdkBaseModel):
    summaries: Optional[list[StackInstanceResourceDriftsSummary]] = Field(default=UNSET, alias="Summaries")
    """A list of StackInstanceResourceDriftsSummary structures that contain information about the specified stack
    instances."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If the previous paginated request didn't return all of the remaining results, the response object's NextToken
    parameter value is set to a token. To retrieve the next set of results, call this action again and assign that token
    to the request object's NextToken parameter. If there are no remaining results, the previous response object's
    NextToken parameter is set to null."""


class ListStackInstanceResourceDriftsOutputDict(TypedDict):
    summaries: NotRequired[list[StackInstanceResourceDriftsSummaryDict]]
    next_token: NotRequired[str]
