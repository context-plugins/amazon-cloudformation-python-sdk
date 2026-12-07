from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DescribeStackRefactorInput(SdkBaseModel):
    stack_refactor_id: str = Field(alias="StackRefactorId")
    """The ID associated with the stack refactor created from the CreateStackRefactor action."""


class DescribeStackRefactorInputDict(TypedDict):
    stack_refactor_id: str
