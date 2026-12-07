from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.detailed_status import DetailedStatusOrStr
from .enums.event_type import EventTypeOrStr
from .enums.hook_failure_mode import HookFailureModeOrStr
from .enums.hook_invocation_point import HookInvocationPointOrStr
from .enums.hook_status import HookStatusOrStr
from .enums.operation_status import OperationStatusOrStr
from .enums.operation_type import OperationTypeOrStr
from .enums.resource_status_aws_cloud_formation_operations_api import ResourceStatusAwsCloudFormationOperationsApiOrStr
from .enums.validation_failure_mode import ValidationFailureModeOrStr
from .enums.validation_status import ValidationStatusOrStr


class OperationEvent(SdkBaseModel):
    event_id: Optional[str] = Field(default=UNSET, alias="EventId")
    """A unique identifier for this event."""

    stack_id: Optional[str] = Field(default=UNSET, alias="StackId")
    """The unique ID name of the instance of the stack."""

    operation_id: Optional[str] = Field(default=UNSET, alias="OperationId")
    """The unique identifier of the operation this event belongs to."""

    operation_type: Optional[OperationTypeOrStr] = Field(default=UNSET, alias="OperationType")
    """The type of operation."""

    operation_status: Optional[OperationStatusOrStr] = Field(default=UNSET, alias="OperationStatus")
    """The current status of the operation."""

    event_type: Optional[EventTypeOrStr] = Field(default=UNSET, alias="EventType")
    """The type of event."""

    logical_resource_id: Optional[str] = Field(default=UNSET, alias="LogicalResourceId")
    """The logical name of the resource as specified in the template."""

    physical_resource_id: Optional[str] = Field(default=UNSET, alias="PhysicalResourceId")
    """The name or unique identifier that corresponds to a physical instance ID of a resource."""

    resource_type: Optional[str] = Field(default=UNSET, alias="ResourceType")
    """Type of resource."""

    timestamp: Optional[RFC3339DateTime] = Field(default=UNSET, alias="Timestamp")
    """Time the status was updated."""

    start_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="StartTime")
    """The time when the event started."""

    end_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="EndTime")
    """The time when the event ended."""

    resource_status: Optional[ResourceStatusAwsCloudFormationOperationsApiOrStr] = Field(
        default=UNSET, alias="ResourceStatus"
    )
    """Current status of the resource."""

    resource_status_reason: Optional[str] = Field(default=UNSET, alias="ResourceStatusReason")
    """Success or failure message associated with the resource."""

    resource_properties: Optional[str] = Field(default=UNSET, alias="ResourceProperties")
    """The properties used to create the resource."""

    client_request_token: Optional[str] = Field(default=UNSET, alias="ClientRequestToken")
    """A unique identifier for the request that initiated this operation."""

    hook_type: Optional[str] = Field(default=UNSET, alias="HookType")
    """The type name of the Hook that was invoked."""

    hook_status: Optional[HookStatusOrStr] = Field(default=UNSET, alias="HookStatus")
    """The status of the Hook invocation."""

    hook_status_reason: Optional[str] = Field(default=UNSET, alias="HookStatusReason")
    """Additional information about the Hook status."""

    hook_invocation_point: Optional[HookInvocationPointOrStr] = Field(default=UNSET, alias="HookInvocationPoint")
    """The point in the operation lifecycle when the Hook was invoked."""

    hook_failure_mode: Optional[HookFailureModeOrStr] = Field(default=UNSET, alias="HookFailureMode")
    """Specifies how Hook failures are handled."""

    detailed_status: Optional[DetailedStatusOrStr] = Field(default=UNSET, alias="DetailedStatus")
    """Additional status information about the operation."""

    validation_failure_mode: Optional[ValidationFailureModeOrStr] = Field(default=UNSET, alias="ValidationFailureMode")
    """Specifies how validation failures are handled."""

    validation_name: Optional[str] = Field(default=UNSET, alias="ValidationName")
    """The name of the validation that was performed."""

    validation_status: Optional[ValidationStatusOrStr] = Field(default=UNSET, alias="ValidationStatus")
    """The status of the validation."""

    validation_status_reason: Optional[str] = Field(default=UNSET, alias="ValidationStatusReason")
    """Additional information about the validation status."""

    validation_path: Optional[str] = Field(default=UNSET, alias="ValidationPath")
    """The path within the resource where the validation was applied."""


class OperationEventDict(TypedDict):
    event_id: NotRequired[str]
    stack_id: NotRequired[str]
    operation_id: NotRequired[str]
    operation_type: NotRequired[OperationTypeOrStr]
    operation_status: NotRequired[OperationStatusOrStr]
    event_type: NotRequired[EventTypeOrStr]
    logical_resource_id: NotRequired[str]
    physical_resource_id: NotRequired[str]
    resource_type: NotRequired[str]
    timestamp: NotRequired[RFC3339DateTime]
    start_time: NotRequired[RFC3339DateTime]
    end_time: NotRequired[RFC3339DateTime]
    resource_status: NotRequired[ResourceStatusAwsCloudFormationOperationsApiOrStr]
    resource_status_reason: NotRequired[str]
    resource_properties: NotRequired[str]
    client_request_token: NotRequired[str]
    hook_type: NotRequired[str]
    hook_status: NotRequired[HookStatusOrStr]
    hook_status_reason: NotRequired[str]
    hook_invocation_point: NotRequired[HookInvocationPointOrStr]
    hook_failure_mode: NotRequired[HookFailureModeOrStr]
    detailed_status: NotRequired[DetailedStatusOrStr]
    validation_failure_mode: NotRequired[ValidationFailureModeOrStr]
    validation_name: NotRequired[str]
    validation_status: NotRequired[ValidationStatusOrStr]
    validation_status_reason: NotRequired[str]
    validation_path: NotRequired[str]
