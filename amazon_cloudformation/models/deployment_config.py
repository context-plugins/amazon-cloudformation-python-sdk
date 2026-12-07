from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.mode import ModeOrStr


class DeploymentConfig(SdkBaseModel):
    mode: Optional[ModeOrStr] = Field(default=UNSET, alias="Mode")
    """Specifies the deployment mode for the stack operation. Possible values are: STANDARD - Use the standard
    deployment behavior, ensuring resources are ready to serve traffic before completing the operation. This is the
    default. You do not need to specify this value explicitly. EXPRESS - Complete the stack operation when resource
    configuration is applied, without waiting for resources to become ready to serve traffic. Resources continue
    becoming ready in the background."""

    disable_rollback: Optional[bool] = Field(default=UNSET, alias="DisableRollback")
    """Specifies whether to disable rollback of the stack if the stack operation fails. Default: false"""


class DeploymentConfigDict(TypedDict):
    mode: NotRequired[ModeOrStr]
    disable_rollback: NotRequired[bool]
