from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionDeleteChangeSetRequest(SdkBaseModel):
    action: Literal["DeleteChangeSet"] = Field(default="DeleteChangeSet", alias="Action")
    version: Literal["2010-05-15"] = Field(default="2010-05-15", alias="Version")
    change_set_name: str = Field(alias="ChangeSetName")
    """The name or Amazon Resource Name (ARN) of the change set that you want to delete."""

    stack_name: Optional[str] = Field(default=UNSET, alias="StackName")
    """If you specified the name of a change set to delete, specify the stack name or Amazon Resource Name (ARN) that's
    associated with it."""


class ActionDeleteChangeSetRequestDict(TypedDict):
    action: Literal["DeleteChangeSet"]
    version: Literal["2010-05-15"]
    change_set_name: str
    stack_name: NotRequired[str]
