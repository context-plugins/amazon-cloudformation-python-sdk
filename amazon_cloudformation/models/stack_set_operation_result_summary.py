from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .account_gate_result import AccountGateResult, AccountGateResultDict
from .enums.status_stack_set_operation_result_summary import StatusStackSetOperationResultSummaryOrStr


class StackSetOperationResultSummary(SdkBaseModel):
    account: Optional[str] = Field(default=UNSET, alias="Account")
    """[Self-managed permissions] The name of the Amazon Web Services account for this operation result."""

    region: Optional[str] = Field(default=UNSET, alias="Region")
    """The name of the Amazon Web Services Region for this operation result."""

    status: Optional[StatusStackSetOperationResultSummaryOrStr] = Field(default=UNSET, alias="Status")
    """The result status of the StackSet operation for the given account in the given Region. CANCELLED: The operation
    in the specified account and Region has been canceled. This is either because a user has stopped the StackSet
    operation, or because the failure tolerance of the StackSet operation has been exceeded. FAILED: The operation in
    the specified account and Region failed. If the StackSet operation fails in enough accounts within a Region, the
    failure tolerance for the StackSet operation as a whole might be exceeded. RUNNING: The operation in the specified
    account and Region is currently in p"""

    status_reason: Optional[str] = Field(default=UNSET, alias="StatusReason")
    """The reason for the assigned result status."""

    account_gate_result: Optional[AccountGateResult] = Field(default=UNSET, alias="AccountGateResult")
    organizational_unit_id: Optional[str] = Field(default=UNSET, alias="OrganizationalUnitId")
    """[Service-managed permissions] The organization root ID or organizational unit (OU) IDs that you specified for
    DeploymentTargets."""


class StackSetOperationResultSummaryDict(TypedDict):
    account: NotRequired[str]
    region: NotRequired[str]
    status: NotRequired[StatusStackSetOperationResultSummaryOrStr]
    status_reason: NotRequired[str]
    account_gate_result: NotRequired[AccountGateResultDict]
    organizational_unit_id: NotRequired[str]
