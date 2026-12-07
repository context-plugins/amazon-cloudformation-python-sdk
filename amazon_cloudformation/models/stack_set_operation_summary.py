from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.action_stack_set_operation_summary import ActionStackSetOperationSummaryOrStr
from .enums.status_stack_set_operation_summary import StatusStackSetOperationSummaryOrStr
from .stack_set_operation_preferences import StackSetOperationPreferences, StackSetOperationPreferencesDict
from .stack_set_operation_status_details import StackSetOperationStatusDetails, StackSetOperationStatusDetailsDict


class StackSetOperationSummary(SdkBaseModel):
    operation_id: Optional[str] = Field(default=UNSET, alias="OperationId")
    """The unique ID of the StackSet operation."""

    action: Optional[ActionStackSetOperationSummaryOrStr] = Field(default=UNSET, alias="Action")
    """The type of operation: CREATE, UPDATE, or DELETE. Create and delete operations affect only the specified stack
    instances that are associated with the specified StackSet. Update operations affect both the StackSet itself and all
    associated StackSet instances."""

    status: Optional[StatusStackSetOperationSummaryOrStr] = Field(default=UNSET, alias="Status")
    """The overall status of the operation. FAILED: The operation exceeded the specified failure tolerance. The failure
    tolerance value that you've set for an operation is applied for each Region during stack create and update
    operations. If the number of failed stacks within a Region exceeds the failure tolerance, the status of the
    operation in the Region is set to FAILED. This in turn sets the status of the operation as a whole to FAILED, and
    CloudFormation cancels the operation in any remaining Regions. QUEUED: [Service-managed permissions] For automatic
    deployments that require a sequence of oper"""

    creation_timestamp: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreationTimestamp")
    """The time at which the operation was initiated. Note that the creation times for the StackSet operation might
    differ from the creation time of the individual stacks themselves. This is because CloudFormation needs to perform
    preparatory work for the operation, such as dispatching the work to the requested Regions, before actually creating
    the first stacks."""

    end_timestamp: Optional[RFC3339DateTime] = Field(default=UNSET, alias="EndTimestamp")
    """The time at which the StackSet operation ended, across all accounts and Regions specified. Note that this doesn't
    necessarily mean that the StackSet operation was successful, or even attempted, in each account or Region."""

    status_reason: Optional[str] = Field(default=UNSET, alias="StatusReason")
    """The status of the operation in details."""

    status_details: Optional[StackSetOperationStatusDetails] = Field(default=UNSET, alias="StatusDetails")
    operation_preferences: Optional[StackSetOperationPreferences] = Field(default=UNSET, alias="OperationPreferences")


class StackSetOperationSummaryDict(TypedDict):
    operation_id: NotRequired[str]
    action: NotRequired[ActionStackSetOperationSummaryOrStr]
    status: NotRequired[StatusStackSetOperationSummaryOrStr]
    creation_timestamp: NotRequired[RFC3339DateTime]
    end_timestamp: NotRequired[RFC3339DateTime]
    status_reason: NotRequired[str]
    status_details: NotRequired[StackSetOperationStatusDetailsDict]
    operation_preferences: NotRequired[StackSetOperationPreferencesDict]
