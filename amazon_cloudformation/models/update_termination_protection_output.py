from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UpdateTerminationProtectionOutput(SdkBaseModel):
    stack_id: Optional[str] = Field(default=UNSET, alias="StackId")
    """The unique ID of the stack."""


class UpdateTerminationProtectionOutputDict(TypedDict):
    stack_id: NotRequired[str]
