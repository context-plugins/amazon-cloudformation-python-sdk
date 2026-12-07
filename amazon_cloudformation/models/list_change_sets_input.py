from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListChangeSetsInput(SdkBaseModel):
    stack_name: str = Field(alias="StackName")
    """The name or the Amazon Resource Name (ARN) of the stack for which you want to list change sets."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token for the next set of items to return. (You received this token from a previous call.)"""


class ListChangeSetsInputDict(TypedDict):
    stack_name: str
    next_token: NotRequired[str]
