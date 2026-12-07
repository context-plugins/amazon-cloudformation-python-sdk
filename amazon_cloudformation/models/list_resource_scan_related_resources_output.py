from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .scanned_resource import ScannedResource, ScannedResourceDict


class ListResourceScanRelatedResourcesOutput(SdkBaseModel):
    related_resources: Optional[list[ScannedResource]] = Field(default=UNSET, alias="RelatedResources")
    """List of up to MaxResults resources in the specified resource scan related to the specified resources."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If the request doesn't return all the remaining results, NextToken is set to a token. To retrieve the next set of
    results, call ListResourceScanRelatedResources again and use that value for the NextToken parameter. If the request
    returns all results, NextToken is set to an empty string."""


class ListResourceScanRelatedResourcesOutputDict(TypedDict):
    related_resources: NotRequired[list[ScannedResourceDict]]
    next_token: NotRequired[str]
