from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .scanned_resource_identifier import ScannedResourceIdentifier, ScannedResourceIdentifierDict


class ActionListResourceScanRelatedResourcesRequest(SdkBaseModel):
    action: Literal["ListResourceScanRelatedResources"] = Field(
        default="ListResourceScanRelatedResources", alias="Action"
    )
    version: Literal["2010-05-15"] = Field(default="2010-05-15", alias="Version")
    resource_scan_id: str = Field(alias="ResourceScanId")
    """The Amazon Resource Name (ARN) of the resource scan."""

    resources: list[ScannedResourceIdentifier] = Field(alias="Resources")
    """The list of resources for which you want to get the related resources. Up to 100 resources can be provided."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token for the next set of items to return. (You received this token from a previous call.)"""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """If the number of available results exceeds this maximum, the response includes a NextToken value that you can use
    for the NextToken parameter to get the next set of results. By default the ListResourceScanRelatedResources API
    action will return up to 100 results in each response. The maximum value is 100."""


class ActionListResourceScanRelatedResourcesRequestDict(TypedDict):
    action: Literal["ListResourceScanRelatedResources"]
    version: Literal["2010-05-15"]
    resource_scan_id: str
    resources: list[ScannedResourceIdentifierDict]
    next_token: NotRequired[str]
    max_results: NotRequired[int]
