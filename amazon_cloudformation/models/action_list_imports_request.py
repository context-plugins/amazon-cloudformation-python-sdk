from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionListImportsRequest(SdkBaseModel):
    action: Literal["ListImports"] = Field(default="ListImports", alias="Action")
    version: Literal["2010-05-15"] = Field(default="2010-05-15", alias="Version")
    export_name: str = Field(alias="ExportName")
    """The name of the exported output value. CloudFormation returns the stack names that are importing this value."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token for the next set of items to return. (You received this token from a previous call.)"""


class ActionListImportsRequestDict(TypedDict):
    action: Literal["ListImports"]
    version: Literal["2010-05-15"]
    export_name: str
    next_token: NotRequired[str]
