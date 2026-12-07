from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DeleteChangeSetInput(SdkBaseModel):
    change_set_name: str = Field(alias="ChangeSetName")
    """The name or Amazon Resource Name (ARN) of the change set that you want to delete."""

    stack_name: Optional[str] = Field(default=UNSET, alias="StackName")
    """If you specified the name of a change set to delete, specify the stack name or Amazon Resource Name (ARN) that's
    associated with it."""


class DeleteChangeSetInputDict(TypedDict):
    change_set_name: str
    stack_name: NotRequired[str]
