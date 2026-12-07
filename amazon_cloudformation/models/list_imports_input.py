from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListImportsInput(SdkBaseModel):
    export_name: str = Field(alias="ExportName")
    """The name of the exported output value. CloudFormation returns the stack names that are importing this value."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token for the next set of items to return. (You received this token from a previous call.)"""


class ListImportsInputDict(TypedDict):
    export_name: str
    next_token: NotRequired[str]
