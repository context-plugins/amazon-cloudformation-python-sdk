from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionGetHookResultRequest(SdkBaseModel):
    action: Literal["GetHookResult"] = Field(default="GetHookResult", alias="Action")
    version: Literal["2010-05-15"] = Field(default="2010-05-15", alias="Version")
    hook_result_id: Optional[str] = Field(default=UNSET, alias="HookResultId")
    """The unique identifier (ID) of the Hook invocation result that you want details about. You can get the ID from the
    ListHookResults operation."""


class ActionGetHookResultRequestDict(TypedDict):
    action: Literal["GetHookResult"]
    version: Literal["2010-05-15"]
    hook_result_id: NotRequired[str]
