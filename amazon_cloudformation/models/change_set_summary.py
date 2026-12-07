from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.execution_status import ExecutionStatusOrStr
from .enums.status import StatusOrStr


class ChangeSetSummary(SdkBaseModel):
    stack_id: Optional[str] = Field(default=UNSET, alias="StackId")
    """The ID of the stack with which the change set is associated."""

    stack_name: Optional[str] = Field(default=UNSET, alias="StackName")
    """The name of the stack with which the change set is associated."""

    change_set_id: Optional[str] = Field(default=UNSET, alias="ChangeSetId")
    """The ID of the change set."""

    change_set_name: Optional[str] = Field(default=UNSET, alias="ChangeSetName")
    """The name of the change set."""

    execution_status: Optional[ExecutionStatusOrStr] = Field(default=UNSET, alias="ExecutionStatus")
    """If the change set execution status is AVAILABLE, you can execute the change set. If you can't execute the change
    set, the status indicates why. For example, a change set might be in an UNAVAILABLE state because CloudFormation is
    still creating it or in an OBSOLETE state because the stack was already updated."""

    status: Optional[StatusOrStr] = Field(default=UNSET, alias="Status")
    """The state of the change set, such as CREATE_PENDING, CREATE_COMPLETE, or FAILED."""

    status_reason: Optional[str] = Field(default=UNSET, alias="StatusReason")
    """A description of the change set's status. For example, if your change set is in the FAILED state, CloudFormation
    shows the error message."""

    creation_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreationTime")
    """The start time when the change set was created, in UTC."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """Descriptive information about the change set."""

    include_nested_stacks: Optional[bool] = Field(default=UNSET, alias="IncludeNestedStacks")
    """Specifies the current setting of IncludeNestedStacks for the change set."""

    parent_change_set_id: Optional[str] = Field(default=UNSET, alias="ParentChangeSetId")
    """The parent change set ID."""

    root_change_set_id: Optional[str] = Field(default=UNSET, alias="RootChangeSetId")
    """The root change set ID."""

    import_existing_resources: Optional[bool] = Field(default=UNSET, alias="ImportExistingResources")
    """Indicates if the change set imports resources that already exist."""


class ChangeSetSummaryDict(TypedDict):
    stack_id: NotRequired[str]
    stack_name: NotRequired[str]
    change_set_id: NotRequired[str]
    change_set_name: NotRequired[str]
    execution_status: NotRequired[ExecutionStatusOrStr]
    status: NotRequired[StatusOrStr]
    status_reason: NotRequired[str]
    creation_time: NotRequired[RFC3339DateTime]
    description: NotRequired[str]
    include_nested_stacks: NotRequired[bool]
    parent_change_set_id: NotRequired[str]
    root_change_set_id: NotRequired[str]
    import_existing_resources: NotRequired[bool]
