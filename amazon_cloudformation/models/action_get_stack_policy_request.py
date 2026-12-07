from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ActionGetStackPolicyRequest(SdkBaseModel):
    action: Literal["GetStackPolicy"] = Field(default="GetStackPolicy", alias="Action")
    version: Literal["2010-05-15"] = Field(default="2010-05-15", alias="Version")
    stack_name: str = Field(alias="StackName")
    """The name or unique stack ID that's associated with the stack whose policy you want to get."""


class ActionGetStackPolicyRequestDict(TypedDict):
    action: Literal["GetStackPolicy"]
    version: Literal["2010-05-15"]
    stack_name: str
