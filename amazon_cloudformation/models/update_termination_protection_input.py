from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class UpdateTerminationProtectionInput(SdkBaseModel):
    enable_termination_protection: bool = Field(alias="EnableTerminationProtection")
    """Whether to enable termination protection on the specified stack."""

    stack_name: str = Field(alias="StackName")
    """The name or unique ID of the stack for which you want to set termination protection."""


class UpdateTerminationProtectionInputDict(TypedDict):
    enable_termination_protection: bool
    stack_name: str
