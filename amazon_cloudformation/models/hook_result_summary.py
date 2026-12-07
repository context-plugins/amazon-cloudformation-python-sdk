from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.failure_mode_variant_wqtarb import FailureModeVariantWqtarbOrStr
from .enums.invocation_point import InvocationPointOrStr
from .enums.status_hookinprogress import StatusHookinprogressOrStr
from .enums.target_type_hook_result_summary import TargetTypeHookResultSummaryOrStr


class HookResultSummary(SdkBaseModel):
    hook_result_id: Optional[str] = Field(default=UNSET, alias="HookResultId")
    """The unique identifier for this Hook invocation result."""

    invocation_point: Optional[InvocationPointOrStr] = Field(default=UNSET, alias="InvocationPoint")
    """The specific point in the provisioning process where the Hook is invoked."""

    failure_mode: Optional[FailureModeVariantWqtarbOrStr] = Field(default=UNSET, alias="FailureMode")
    """The failure mode of the invocation."""

    type_name: Optional[str] = Field(default=UNSET, alias="TypeName")
    """The name of the Hook that was invoked."""

    type_version_id: Optional[str] = Field(default=UNSET, alias="TypeVersionId")
    """The version of the Hook that was invoked."""

    type_configuration_version_id: Optional[str] = Field(default=UNSET, alias="TypeConfigurationVersionId")
    """The version of the Hook configuration."""

    status: Optional[StatusHookinprogressOrStr] = Field(default=UNSET, alias="Status")
    """The status of the Hook invocation. The following statuses are possible: HOOK_IN_PROGRESS: The Hook is currently
    running. HOOK_COMPLETE_SUCCEEDED: The Hook completed successfully. HOOK_COMPLETE_FAILED: The Hook completed but
    failed validation. HOOK_FAILED: The Hook encountered an error during execution."""

    hook_status_reason: Optional[str] = Field(default=UNSET, alias="HookStatusReason")
    """A description of the Hook results status. For example, if the Hook result is in a failed state, this may contain
    additional information for the failed state."""

    invoked_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="InvokedAt")
    """The timestamp when the Hook was invoked. Only shown in responses when the request does not specify TargetType and
    TargetId filters."""

    target_type: Optional[TargetTypeHookResultSummaryOrStr] = Field(default=UNSET, alias="TargetType")
    """The target type that the Hook was invoked against."""

    target_id: Optional[str] = Field(default=UNSET, alias="TargetId")
    """The unique identifier of the Hook invocation target."""

    type_arn: Optional[str] = Field(default=UNSET, alias="TypeArn")
    """The ARN of the Hook that was invoked."""

    hook_execution_target: Optional[str] = Field(default=UNSET, alias="HookExecutionTarget")
    """The Amazon Resource Name (ARN) of the target stack or request token of the Cloud Control API operation. Only
    shown in responses when the request does not specify TargetType and TargetId filters."""


class HookResultSummaryDict(TypedDict):
    hook_result_id: NotRequired[str]
    invocation_point: NotRequired[InvocationPointOrStr]
    failure_mode: NotRequired[FailureModeVariantWqtarbOrStr]
    type_name: NotRequired[str]
    type_version_id: NotRequired[str]
    type_configuration_version_id: NotRequired[str]
    status: NotRequired[StatusHookinprogressOrStr]
    hook_status_reason: NotRequired[str]
    invoked_at: NotRequired[RFC3339DateTime]
    target_type: NotRequired[TargetTypeHookResultSummaryOrStr]
    target_id: NotRequired[str]
    type_arn: NotRequired[str]
    hook_execution_target: NotRequired[str]
