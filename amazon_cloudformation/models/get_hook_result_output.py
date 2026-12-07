from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .annotation import Annotation, AnnotationDict
from .enums.failure_mode_variant_wqtarb import FailureModeVariantWqtarbOrStr
from .enums.invocation_point import InvocationPointOrStr
from .enums.status_hookinprogress import StatusHookinprogressOrStr
from .hook_target import HookTarget, HookTargetDict


class GetHookResultOutput(SdkBaseModel):
    hook_result_id: Optional[str] = Field(default=UNSET, alias="HookResultId")
    """The unique identifier of the Hook result."""

    invocation_point: Optional[InvocationPointOrStr] = Field(default=UNSET, alias="InvocationPoint")
    """The specific point in the provisioning process where the Hook is invoked."""

    failure_mode: Optional[FailureModeVariantWqtarbOrStr] = Field(default=UNSET, alias="FailureMode")
    """The failure mode of the invocation."""

    type_name: Optional[str] = Field(default=UNSET, alias="TypeName")
    """The name of the Hook that was invoked."""

    original_type_name: Optional[str] = Field(default=UNSET, alias="OriginalTypeName")
    """The original public type name of the Hook when an alias is used. For example, if you activate
    AWS::Hooks::GuardHook with alias MyCompany::Custom::GuardHook, then TypeName will be MyCompany::Custom::GuardHook
    and OriginalTypeName will be AWS::Hooks::GuardHook."""

    type_version_id: Optional[str] = Field(default=UNSET, alias="TypeVersionId")
    """The version identifier of the Hook that was invoked."""

    type_configuration_version_id: Optional[str] = Field(default=UNSET, alias="TypeConfigurationVersionId")
    """The version identifier of the Hook configuration data that was used during invocation."""

    type_arn: Optional[str] = Field(default=UNSET, alias="TypeArn")
    """The Amazon Resource Name (ARN) of the Hook."""

    status: Optional[StatusHookinprogressOrStr] = Field(default=UNSET, alias="Status")
    """The status of the Hook invocation. The following statuses are possible: HOOK_IN_PROGRESS: The Hook is currently
    running. HOOK_COMPLETE_SUCCEEDED: The Hook completed successfully. HOOK_COMPLETE_FAILED: The Hook completed but
    failed validation. HOOK_FAILED: The Hook encountered an error during execution."""

    hook_status_reason: Optional[str] = Field(default=UNSET, alias="HookStatusReason")
    """A message that provides additional details about the Hook invocation status."""

    invoked_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="InvokedAt")
    """The timestamp when the Hook was invoked."""

    target: Optional[HookTarget] = Field(default=UNSET, alias="Target")
    annotations: Optional[list[Annotation]] = Field(default=UNSET, alias="Annotations")
    """A list of objects with additional information and guidance that can help you resolve a failed Hook invocation."""


class GetHookResultOutputDict(TypedDict):
    hook_result_id: NotRequired[str]
    invocation_point: NotRequired[InvocationPointOrStr]
    failure_mode: NotRequired[FailureModeVariantWqtarbOrStr]
    type_name: NotRequired[str]
    original_type_name: NotRequired[str]
    type_version_id: NotRequired[str]
    type_configuration_version_id: NotRequired[str]
    type_arn: NotRequired[str]
    status: NotRequired[StatusHookinprogressOrStr]
    hook_status_reason: NotRequired[str]
    invoked_at: NotRequired[RFC3339DateTime]
    target: NotRequired[HookTargetDict]
    annotations: NotRequired[list[AnnotationDict]]
