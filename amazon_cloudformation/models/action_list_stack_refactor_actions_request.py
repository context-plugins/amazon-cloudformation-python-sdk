from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionListStackRefactorActionsRequest(SdkBaseModel):
    action: Literal["ListStackRefactorActions"] = Field(default="ListStackRefactorActions", alias="Action")
    version: Literal["2010-05-15"] = Field(default="2010-05-15", alias="Version")
    stack_refactor_id: str = Field(alias="StackRefactorId")
    """The ID associated with the stack refactor created from the CreateStackRefactor action."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token for the next set of items to return. (You received this token from a previous call.)"""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of results to be returned with a single call. If the number of available results exceeds this
    maximum, the response includes a NextToken value that you can assign to the NextToken request parameter to get the
    next set of results."""


class ActionListStackRefactorActionsRequestDict(TypedDict):
    action: Literal["ListStackRefactorActions"]
    version: Literal["2010-05-15"]
    stack_refactor_id: str
    next_token: NotRequired[str]
    max_results: NotRequired[int]
