from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_aws_cloud_formation_operations_api import StatusAwsCloudFormationOperationsApiOrStr


class AccountGateResult(SdkBaseModel):
    status: Optional[StatusAwsCloudFormationOperationsApiOrStr] = Field(default=UNSET, alias="Status")
    """The status of the account gate function. SUCCEEDED: The account gate function has determined that the account and
    Region passes any requirements for a StackSet operation to occur. CloudFormation proceeds with the stack operation
    in that account and Region. FAILED: The account gate function has determined that the account and Region doesn't
    meet the requirements for a StackSet operation to occur. CloudFormation cancels the StackSet operation in that
    account and Region, and sets the StackSet operation result status for that account and Region to FAILED. SKIPPED:
    CloudFormation has skipped callin"""

    status_reason: Optional[str] = Field(default=UNSET, alias="StatusReason")
    """The reason for the account gate status assigned to this account and Region for the StackSet operation."""


class AccountGateResultDict(TypedDict):
    status: NotRequired[StatusAwsCloudFormationOperationsApiOrStr]
    status_reason: NotRequired[str]
