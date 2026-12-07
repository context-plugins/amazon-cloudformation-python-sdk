from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .change_set_hook_target_details import ChangeSetHookTargetDetails, ChangeSetHookTargetDetailsDict
from .enums.failure_mode import FailureModeOrStr
from .enums.invocation_point import InvocationPointOrStr


class ChangeSetHook(SdkBaseModel):
    invocation_point: Optional[InvocationPointOrStr] = Field(default=UNSET, alias="InvocationPoint")
    """The specific point in the provisioning process where the Hook is invoked."""

    failure_mode: Optional[FailureModeOrStr] = Field(default=UNSET, alias="FailureMode")
    """Specify the Hook failure mode for non-compliant resources in the followings ways. FAIL Stops provisioning
    resources. WARN Allows provisioning to continue with a warning message."""

    type_name: Optional[str] = Field(default=UNSET, alias="TypeName")
    """The unique name for your Hook. Specifies a three-part namespace for your Hook, with a recommended pattern of
    Organization::Service::Hook. The following organization namespaces are reserved and can't be used in your Hook type
    names: Alexa AMZN Amazon ASK AWS Custom Dev"""

    type_version_id: Optional[str] = Field(default=UNSET, alias="TypeVersionId")
    """The version ID of the type specified."""

    type_configuration_version_id: Optional[str] = Field(default=UNSET, alias="TypeConfigurationVersionId")
    """The version ID of the type configuration."""

    target_details: Optional[ChangeSetHookTargetDetails] = Field(default=UNSET, alias="TargetDetails")


class ChangeSetHookDict(TypedDict):
    invocation_point: NotRequired[InvocationPointOrStr]
    failure_mode: NotRequired[FailureModeOrStr]
    type_name: NotRequired[str]
    type_version_id: NotRequired[str]
    type_configuration_version_id: NotRequired[str]
    target_details: NotRequired[ChangeSetHookTargetDetailsDict]
