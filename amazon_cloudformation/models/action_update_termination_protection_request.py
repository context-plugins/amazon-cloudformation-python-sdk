from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ActionUpdateTerminationProtectionRequest(SdkBaseModel):
    action: Literal["UpdateTerminationProtection"] = Field(default="UpdateTerminationProtection", alias="Action")
    version: Literal["2010-05-15"] = Field(default="2010-05-15", alias="Version")
    enable_termination_protection: bool = Field(alias="EnableTerminationProtection")
    """Whether to enable termination protection on the specified stack."""

    stack_name: str = Field(alias="StackName")
    """The name or unique ID of the stack for which you want to set termination protection."""


class ActionUpdateTerminationProtectionRequestDict(TypedDict):
    action: Literal["UpdateTerminationProtection"]
    version: Literal["2010-05-15"]
    enable_termination_protection: bool
    stack_name: str
