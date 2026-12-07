from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionListResourceScanResourcesRequest(SdkBaseModel):
    action: Literal["ListResourceScanResources"] = Field(default="ListResourceScanResources", alias="Action")
    version: Literal["2010-05-15"] = Field(default="2010-05-15", alias="Version")
    resource_scan_id: str = Field(alias="ResourceScanId")
    """The Amazon Resource Name (ARN) of the resource scan."""

    resource_identifier: Optional[str] = Field(default=UNSET, alias="ResourceIdentifier")
    """If specified, the returned resources will have the specified resource identifier (or one of them in the case
    where the resource has multiple identifiers)."""

    resource_type_prefix: Optional[str] = Field(default=UNSET, alias="ResourceTypePrefix")
    """If specified, the returned resources will be of any of the resource types with the specified prefix."""

    tag_key: Optional[str] = Field(default=UNSET, alias="TagKey")
    """If specified, the returned resources will have a matching tag key."""

    tag_value: Optional[str] = Field(default=UNSET, alias="TagValue")
    """If specified, the returned resources will have a matching tag value."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token for the next set of items to return. (You received this token from a previous call.)"""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """If the number of available results exceeds this maximum, the response includes a NextToken value that you can use
    for the NextToken parameter to get the next set of results. By default the ListResourceScanResources API action will
    return at most 100 results in each response. The maximum value is 100."""


class ActionListResourceScanResourcesRequestDict(TypedDict):
    action: Literal["ListResourceScanResources"]
    version: Literal["2010-05-15"]
    resource_scan_id: str
    resource_identifier: NotRequired[str]
    resource_type_prefix: NotRequired[str]
    tag_key: NotRequired[str]
    tag_value: NotRequired[str]
    next_token: NotRequired[str]
    max_results: NotRequired[int]
