from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionListChangeSetsRequest(SdkBaseModel):
    action: Literal["ListChangeSets"] = Field(default="ListChangeSets", alias="Action")
    version: Literal["2010-05-15"] = Field(default="2010-05-15", alias="Version")
    stack_name: str = Field(alias="StackName")
    """The name or the Amazon Resource Name (ARN) of the stack for which you want to list change sets."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token for the next set of items to return. (You received this token from a previous call.)"""


class ActionListChangeSetsRequestDict(TypedDict):
    action: Literal["ListChangeSets"]
    version: Literal["2010-05-15"]
    stack_name: str
    next_token: NotRequired[str]
