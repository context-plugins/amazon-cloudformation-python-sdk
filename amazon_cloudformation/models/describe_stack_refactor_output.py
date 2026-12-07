from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.execution_status_aws_cloud_formation_stack_refactor_api import (
    ExecutionStatusAwsCloudFormationStackRefactorApiOrStr,
)
from .enums.status_aws_cloud_formation_stack_refactor_api import StatusAwsCloudFormationStackRefactorApiOrStr


class DescribeStackRefactorOutput(SdkBaseModel):
    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description to help you identify the refactor."""

    stack_refactor_id: Optional[str] = Field(default=UNSET, alias="StackRefactorId")
    """The ID associated with the stack refactor created from the CreateStackRefactor action."""

    stack_ids: Optional[list[str]] = Field(default=UNSET, alias="StackIds")
    """The unique ID for each stack."""

    execution_status: Optional[ExecutionStatusAwsCloudFormationStackRefactorApiOrStr] = Field(
        default=UNSET, alias="ExecutionStatus"
    )
    """The stack refactor execution operation status that's provided after calling the ExecuteStackRefactor action."""

    execution_status_reason: Optional[str] = Field(default=UNSET, alias="ExecutionStatusReason")
    """A detailed explanation for the stack refactor ExecutionStatus."""

    status: Optional[StatusAwsCloudFormationStackRefactorApiOrStr] = Field(default=UNSET, alias="Status")
    """The stack refactor operation status that's provided after calling the CreateStackRefactor action."""

    status_reason: Optional[str] = Field(default=UNSET, alias="StatusReason")
    """A detailed explanation for the stack refactor operation Status."""


class DescribeStackRefactorOutputDict(TypedDict):
    description: NotRequired[str]
    stack_refactor_id: NotRequired[str]
    stack_ids: NotRequired[list[str]]
    execution_status: NotRequired[ExecutionStatusAwsCloudFormationStackRefactorApiOrStr]
    execution_status_reason: NotRequired[str]
    status: NotRequired[StatusAwsCloudFormationStackRefactorApiOrStr]
    status_reason: NotRequired[str]
