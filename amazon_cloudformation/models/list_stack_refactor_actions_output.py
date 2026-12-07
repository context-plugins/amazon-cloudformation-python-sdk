from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .stack_refactor_action import StackRefactorAction, StackRefactorActionDict


class ListStackRefactorActionsOutput(SdkBaseModel):
    stack_refactor_actions: list[StackRefactorAction] = Field(alias="StackRefactorActions")
    """The stack refactor actions."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If the request doesn't return all the remaining results, NextToken is set to a token. To retrieve the next set of
    results, call this action again and assign that token to the request object's NextToken parameter. If the request
    returns all results, NextToken is set to null."""


class ListStackRefactorActionsOutputDict(TypedDict):
    stack_refactor_actions: list[StackRefactorActionDict]
    next_token: NotRequired[str]
