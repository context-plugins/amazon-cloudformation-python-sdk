from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .scanned_resource import ScannedResource, ScannedResourceDict


class ListResourceScanResourcesOutput(SdkBaseModel):
    resources: Optional[list[ScannedResource]] = Field(default=UNSET, alias="Resources")
    """List of up to MaxResults resources in the specified resource scan that match all of the specified filters."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If the request doesn't return all the remaining results, NextToken is set to a token. To retrieve the next set of
    results, call ListResourceScanResources again and use that value for the NextToken parameter. If the request returns
    all results, NextToken is set to an empty string."""


class ListResourceScanResourcesOutputDict(TypedDict):
    resources: NotRequired[list[ScannedResourceDict]]
    next_token: NotRequired[str]
