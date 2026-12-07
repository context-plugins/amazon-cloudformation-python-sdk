from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ActionDescribeStackRefactorRequest(SdkBaseModel):
    action: Literal["DescribeStackRefactor"] = Field(default="DescribeStackRefactor", alias="Action")
    version: Literal["2010-05-15"] = Field(default="2010-05-15", alias="Version")
    stack_refactor_id: str = Field(alias="StackRefactorId")
    """The ID associated with the stack refactor created from the CreateStackRefactor action."""


class ActionDescribeStackRefactorRequestDict(TypedDict):
    action: Literal["DescribeStackRefactor"]
    version: Literal["2010-05-15"]
    stack_refactor_id: str
