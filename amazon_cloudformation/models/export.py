from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Export(SdkBaseModel):
    exporting_stack_id: Optional[str] = Field(default=UNSET, alias="ExportingStackId")
    """The stack that contains the exported output name and value."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of exported output value. Use this name and the Fn::ImportValue function to import the associated value
    into other stacks. The name is defined in the Export field in the associated stack's Outputs section."""

    value: Optional[str] = Field(default=UNSET, alias="Value")
    """The value of the exported output, such as a resource physical ID. This value is defined in the Export field in
    the associated stack's Outputs section."""


class ExportDict(TypedDict):
    exporting_stack_id: NotRequired[str]
    name: NotRequired[str]
    value: NotRequired[str]
