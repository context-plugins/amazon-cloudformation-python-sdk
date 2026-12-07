from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionListGeneratedTemplatesRequest(SdkBaseModel):
    action: Literal["ListGeneratedTemplates"] = Field(default="ListGeneratedTemplates", alias="Action")
    version: Literal["2010-05-15"] = Field(default="2010-05-15", alias="Version")
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token for the next set of items to return. (You received this token from a previous call.)"""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """If the number of available results exceeds this maximum, the response includes a NextToken value that you can use
    for the NextToken parameter to get the next set of results. By default the ListGeneratedTemplates API action will
    return at most 50 results in each response. The maximum value is 100."""


class ActionListGeneratedTemplatesRequestDict(TypedDict):
    action: Literal["ListGeneratedTemplates"]
    version: Literal["2010-05-15"]
    next_token: NotRequired[str]
    max_results: NotRequired[int]
