from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.stack_status_filter import StackStatusFilterOrStr


class ListStacksInput(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token for the next set of items to return. (You received this token from a previous call.)"""

    stack_status_filter: Optional[list[StackStatusFilterOrStr]] = Field(default=UNSET, alias="StackStatusFilter")
    """Stack status to use as a filter. Specify one or more stack status codes to list only stacks with the specified
    status codes. For a complete list of stack status codes, see the StackStatus parameter of the Stack data type."""


class ListStacksInputDict(TypedDict):
    next_token: NotRequired[str]
    stack_status_filter: NotRequired[list[StackStatusFilterOrStr]]
