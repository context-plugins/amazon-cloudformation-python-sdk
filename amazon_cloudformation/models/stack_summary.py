from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.stack_status_stack_summary import StackStatusStackSummaryOrStr
from .operation_entry import OperationEntry, OperationEntryDict
from .stack_drift_information_summary import StackDriftInformationSummary, StackDriftInformationSummaryDict


class StackSummary(SdkBaseModel):
    stack_id: Optional[str] = Field(default=UNSET, alias="StackId")
    """Unique stack identifier."""

    stack_name: str = Field(alias="StackName")
    """The name associated with the stack."""

    template_description: Optional[str] = Field(default=UNSET, alias="TemplateDescription")
    """The template description of the template used to create the stack."""

    creation_time: RFC3339DateTime = Field(alias="CreationTime")
    """The time the stack was created."""

    last_updated_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastUpdatedTime")
    """The time the stack was last updated. This field will only be returned if the stack has been updated at least
    once."""

    deletion_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="DeletionTime")
    """The time the stack was deleted."""

    stack_status: StackStatusStackSummaryOrStr = Field(alias="StackStatus")
    """The current status of the stack."""

    stack_status_reason: Optional[str] = Field(default=UNSET, alias="StackStatusReason")
    """Success/Failure message associated with the stack status."""

    parent_id: Optional[str] = Field(default=UNSET, alias="ParentId")
    """For nested stacks, the stack ID of the direct parent of this stack. For the first level of nested stacks, the
    root stack is also the parent stack. For more information, see Nested stacks in the CloudFormation User Guide."""

    root_id: Optional[str] = Field(default=UNSET, alias="RootId")
    """For nested stacks, the stack ID of the top-level stack to which the nested stack ultimately belongs. For more
    information, see Nested stacks in the CloudFormation User Guide."""

    drift_information: Optional[StackDriftInformationSummary] = Field(default=UNSET, alias="DriftInformation")
    last_operations: Optional[list[OperationEntry]] = Field(default=UNSET, alias="LastOperations")
    """Information about the most recent operations performed on this stack."""


class StackSummaryDict(TypedDict):
    stack_id: NotRequired[str]
    stack_name: str
    template_description: NotRequired[str]
    creation_time: RFC3339DateTime
    last_updated_time: NotRequired[RFC3339DateTime]
    deletion_time: NotRequired[RFC3339DateTime]
    stack_status: StackStatusStackSummaryOrStr
    stack_status_reason: NotRequired[str]
    parent_id: NotRequired[str]
    root_id: NotRequired[str]
    drift_information: NotRequired[StackDriftInformationSummaryDict]
    last_operations: NotRequired[list[OperationEntryDict]]
