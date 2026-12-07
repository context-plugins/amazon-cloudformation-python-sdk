from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DescribeAccountLimitsInput(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token for the next set of items to return. (You received this token from a previous call.)"""


class DescribeAccountLimitsInputDict(TypedDict):
    next_token: NotRequired[str]
