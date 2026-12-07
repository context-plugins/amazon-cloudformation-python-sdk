from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .export import Export, ExportDict


class ListExportsOutput(SdkBaseModel):
    exports: Optional[list[Export]] = Field(default=UNSET, alias="Exports")
    """The output for the ListExports action."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If the output exceeds 100 exported output values, a string that identifies the next page of exports. If there is
    no additional page, this value is null."""


class ListExportsOutputDict(TypedDict):
    exports: NotRequired[list[ExportDict]]
    next_token: NotRequired[str]
