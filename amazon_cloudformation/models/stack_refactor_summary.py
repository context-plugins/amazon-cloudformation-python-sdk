from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.execution_status_stack_refactor_summary import ExecutionStatusStackRefactorSummaryOrStr
from .enums.status_aws_cloud_formation_stack_refactor_api import StatusAwsCloudFormationStackRefactorApiOrStr


class StackRefactorSummary(SdkBaseModel):
    stack_refactor_id: Optional[str] = Field(default=UNSET, alias="StackRefactorId")
    """The ID associated with the stack refactor created from the CreateStackRefactor action."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description to help you identify the refactor."""

    execution_status: Optional[ExecutionStatusStackRefactorSummaryOrStr] = Field(default=UNSET, alias="ExecutionStatus")
    """The operation status that's provided after calling the ExecuteStackRefactor action."""

    execution_status_reason: Optional[str] = Field(default=UNSET, alias="ExecutionStatusReason")
    """A detailed explanation for the stack refactor ExecutionStatus."""

    status: Optional[StatusAwsCloudFormationStackRefactorApiOrStr] = Field(default=UNSET, alias="Status")
    """The stack refactor operation status that's provided after calling the CreateStackRefactor action."""

    status_reason: Optional[str] = Field(default=UNSET, alias="StatusReason")
    """A detailed explanation for the stack refactor Status."""


class StackRefactorSummaryDict(TypedDict):
    stack_refactor_id: NotRequired[str]
    description: NotRequired[str]
    execution_status: NotRequired[ExecutionStatusStackRefactorSummaryOrStr]
    execution_status_reason: NotRequired[str]
    status: NotRequired[StatusAwsCloudFormationStackRefactorApiOrStr]
    status_reason: NotRequired[str]
