from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionDescribeAccountLimitsRequest(SdkBaseModel):
    action: Literal["DescribeAccountLimits"] = Field(default="DescribeAccountLimits", alias="Action")
    version: Literal["2010-05-15"] = Field(default="2010-05-15", alias="Version")
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token for the next set of items to return. (You received this token from a previous call.)"""


class ActionDescribeAccountLimitsRequestDict(TypedDict):
    action: Literal["DescribeAccountLimits"]
    version: Literal["2010-05-15"]
    next_token: NotRequired[str]
