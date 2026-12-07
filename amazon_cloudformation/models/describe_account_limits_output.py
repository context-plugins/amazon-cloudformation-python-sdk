from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .account_limit import AccountLimit, AccountLimitDict


class DescribeAccountLimitsOutput(SdkBaseModel):
    account_limits: Optional[list[AccountLimit]] = Field(default=UNSET, alias="AccountLimits")
    """An account limit structure that contain a list of CloudFormation account limits and their values."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If the output exceeds 1 MB in size, a string that identifies the next page of limits. If no additional page
    exists, this value is null."""


class DescribeAccountLimitsOutputDict(TypedDict):
    account_limits: NotRequired[list[AccountLimitDict]]
    next_token: NotRequired[str]
