from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Output(SdkBaseModel):
    output_key: Optional[str] = Field(default=UNSET, alias="OutputKey")
    """The key associated with the output."""

    output_value: Optional[str] = Field(default=UNSET, alias="OutputValue")
    """The value associated with the output."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """User defined description associated with the output."""

    export_name: Optional[str] = Field(default=UNSET, alias="ExportName")
    """The name of the export associated with the output."""


class OutputDict(TypedDict):
    output_key: NotRequired[str]
    output_value: NotRequired[str]
    description: NotRequired[str]
    export_name: NotRequired[str]
