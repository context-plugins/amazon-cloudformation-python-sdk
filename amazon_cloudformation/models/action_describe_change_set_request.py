from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionDescribeChangeSetRequest(SdkBaseModel):
    action: Literal["DescribeChangeSet"] = Field(default="DescribeChangeSet", alias="Action")
    version: Literal["2010-05-15"] = Field(default="2010-05-15", alias="Version")
    change_set_name: str = Field(alias="ChangeSetName")
    """The name or Amazon Resource Name (ARN) of the change set that you want to describe."""

    stack_name: Optional[str] = Field(default=UNSET, alias="StackName")
    """If you specified the name of a change set, specify the stack name or ID (ARN) of the change set you want to
    describe."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token for the next set of items to return. (You received this token from a previous call.)"""

    include_property_values: Optional[bool] = Field(default=UNSET, alias="IncludePropertyValues")
    """If true, the returned changes include detailed changes in the property values."""


class ActionDescribeChangeSetRequestDict(TypedDict):
    action: Literal["DescribeChangeSet"]
    version: Literal["2010-05-15"]
    change_set_name: str
    stack_name: NotRequired[str]
    next_token: NotRequired[str]
    include_property_values: NotRequired[bool]
