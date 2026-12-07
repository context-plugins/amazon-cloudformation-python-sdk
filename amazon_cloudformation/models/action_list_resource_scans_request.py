from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.scan_type_filter import ScanTypeFilterOrStr


class ActionListResourceScansRequest(SdkBaseModel):
    action: Literal["ListResourceScans"] = Field(default="ListResourceScans", alias="Action")
    version: Literal["2010-05-15"] = Field(default="2010-05-15", alias="Version")
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token for the next set of items to return. (You received this token from a previous call.)"""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """If the number of available results exceeds this maximum, the response includes a NextToken value that you can use
    for the NextToken parameter to get the next set of results. The default value is 10. The maximum value is 100."""

    scan_type_filter: Optional[ScanTypeFilterOrStr] = Field(default=UNSET, alias="ScanTypeFilter")
    """The scan type that you want to get summary information about. The default is FULL."""


class ActionListResourceScansRequestDict(TypedDict):
    action: Literal["ListResourceScans"]
    version: Literal["2010-05-15"]
    next_token: NotRequired[str]
    max_results: NotRequired[int]
    scan_type_filter: NotRequired[ScanTypeFilterOrStr]
