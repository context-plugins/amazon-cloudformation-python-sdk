from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .stack import Stack, StackDict


class DescribeStacksOutput(SdkBaseModel):
    stacks: Optional[list[Stack]] = Field(default=UNSET, alias="Stacks")
    """A list of stack structures."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If the output exceeds 1 MB in size, a string that identifies the next page of stacks. If no additional page
    exists, this value is null."""


class DescribeStacksOutputDict(TypedDict):
    stacks: NotRequired[list[StackDict]]
    next_token: NotRequired[str]
