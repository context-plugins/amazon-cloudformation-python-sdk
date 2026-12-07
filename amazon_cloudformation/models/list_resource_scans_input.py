from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.scan_type_filter import ScanTypeFilterOrStr


class ListResourceScansInput(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token for the next set of items to return. (You received this token from a previous call.)"""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """If the number of available results exceeds this maximum, the response includes a NextToken value that you can use
    for the NextToken parameter to get the next set of results. The default value is 10. The maximum value is 100."""

    scan_type_filter: Optional[ScanTypeFilterOrStr] = Field(default=UNSET, alias="ScanTypeFilter")
    """The scan type that you want to get summary information about. The default is FULL."""


class ListResourceScansInputDict(TypedDict):
    next_token: NotRequired[str]
    max_results: NotRequired[int]
    scan_type_filter: NotRequired[ScanTypeFilterOrStr]
