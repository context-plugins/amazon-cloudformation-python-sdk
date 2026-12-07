from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionDescribeStacksRequest(SdkBaseModel):
    action: Literal["DescribeStacks"] = Field(default="DescribeStacks", alias="Action")
    version: Literal["2010-05-15"] = Field(default="2010-05-15", alias="Version")
    stack_name: Optional[str] = Field(default=UNSET, alias="StackName")
    """If you don't pass a parameter to StackName, the API returns a response that describes all resources in the
    account, which can impact performance. This requires ListStacks and DescribeStacks permissions. Consider using the
    ListStacks API if you're not passing a parameter to StackName. The IAM policy below can be added to IAM policies
    when you want to limit resource-level permissions and avoid returning a response when no parameter is sent in the
    request: { "Version": "2012-10-17", "Statement": [{ "Effect": "Deny", "Action": "cloudformation:DescribeStacks",
    "NotResource": "arn:aws:cloudformation"""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token for the next set of items to return. (You received this token from a previous call.)"""


class ActionDescribeStacksRequestDict(TypedDict):
    action: Literal["DescribeStacks"]
    version: Literal["2010-05-15"]
    stack_name: NotRequired[str]
    next_token: NotRequired[str]
