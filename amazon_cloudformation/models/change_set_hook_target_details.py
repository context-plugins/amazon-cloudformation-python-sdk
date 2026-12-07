from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .change_set_hook_resource_target_details import (
    ChangeSetHookResourceTargetDetails,
    ChangeSetHookResourceTargetDetailsDict,
)
from .enums.target_type import TargetTypeOrStr


class ChangeSetHookTargetDetails(SdkBaseModel):
    target_type: Optional[TargetTypeOrStr] = Field(default=UNSET, alias="TargetType")
    """The Hook target type."""

    resource_target_details: Optional[ChangeSetHookResourceTargetDetails] = Field(
        default=UNSET, alias="ResourceTargetDetails"
    )


class ChangeSetHookTargetDetailsDict(TypedDict):
    target_type: NotRequired[TargetTypeOrStr]
    resource_target_details: NotRequired[ChangeSetHookResourceTargetDetailsDict]
