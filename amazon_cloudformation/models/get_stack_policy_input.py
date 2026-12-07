from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetStackPolicyInput(SdkBaseModel):
    stack_name: str = Field(alias="StackName")
    """The name or unique stack ID that's associated with the stack whose policy you want to get."""


class GetStackPolicyInputDict(TypedDict):
    stack_name: str
