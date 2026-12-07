from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetHookResultInput(SdkBaseModel):
    hook_result_id: Optional[str] = Field(default=UNSET, alias="HookResultId")
    """The unique identifier (ID) of the Hook invocation result that you want details about. You can get the ID from the
    ListHookResults operation."""


class GetHookResultInputDict(TypedDict):
    hook_result_id: NotRequired[str]
