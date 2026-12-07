from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CreateStackRefactorOutput(SdkBaseModel):
    stack_refactor_id: str = Field(alias="StackRefactorId")
    """The ID associated with the stack refactor created from the CreateStackRefactor action."""


class CreateStackRefactorOutputDict(TypedDict):
    stack_refactor_id: str
