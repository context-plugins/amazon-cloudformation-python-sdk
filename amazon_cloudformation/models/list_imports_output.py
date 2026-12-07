from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListImportsOutput(SdkBaseModel):
    imports: Optional[list[str]] = Field(default=UNSET, alias="Imports")
    """A list of stack names that are importing the specified exported output value."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """A string that identifies the next page of exports. If there is no additional page, this value is null."""


class ListImportsOutputDict(TypedDict):
    imports: NotRequired[list[str]]
    next_token: NotRequired[str]
