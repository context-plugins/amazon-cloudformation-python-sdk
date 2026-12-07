from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.stack_resource_drift_status import StackResourceDriftStatusOrStr
from .module_info import ModuleInfo, ModuleInfoDict
from .physical_resource_id_context_key_value_pair import (
    PhysicalResourceIdContextKeyValuePair,
    PhysicalResourceIdContextKeyValuePairDict,
)
from .property_difference import PropertyDifference, PropertyDifferenceDict


class StackResourceDrift(SdkBaseModel):
    stack_id: str = Field(alias="StackId")
    """The ID of the stack."""

    logical_resource_id: str = Field(alias="LogicalResourceId")
    """The logical name of the resource specified in the template."""

    physical_resource_id: Optional[str] = Field(default=UNSET, alias="PhysicalResourceId")
    """The name or unique identifier that corresponds to a physical instance ID of a resource supported by
    CloudFormation."""

    physical_resource_id_context: Optional[list[PhysicalResourceIdContextKeyValuePair]] = Field(
        default=UNSET, alias="PhysicalResourceIdContext"
    )
    """Context information that enables CloudFormation to uniquely identify a resource. CloudFormation uses context
    key-value pairs in cases where a resource's logical and physical IDs aren't enough to uniquely identify that
    resource. Each context key-value pair specifies a unique resource that contains the targeted resource."""

    resource_type: str = Field(alias="ResourceType")
    """The type of the resource."""

    expected_properties: Optional[str] = Field(default=UNSET, alias="ExpectedProperties")
    """A JSON structure that contains the expected property values of the stack resource, as defined in the stack
    template and any values specified as template parameters. For resources whose StackResourceDriftStatus is DELETED,
    this structure will not be present."""

    actual_properties: Optional[str] = Field(default=UNSET, alias="ActualProperties")
    """A JSON structure that contains the actual property values of the stack resource. For resources whose
    StackResourceDriftStatus is DELETED, this structure will not be present."""

    property_differences: Optional[list[PropertyDifference]] = Field(default=UNSET, alias="PropertyDifferences")
    """A collection of the resource properties whose actual values differ from their expected values. These will be
    present only for resources whose StackResourceDriftStatus is MODIFIED."""

    stack_resource_drift_status: StackResourceDriftStatusOrStr = Field(alias="StackResourceDriftStatus")
    """Status of the resource's actual configuration compared to its expected configuration. DELETED: The resource
    differs from its expected template configuration because the resource has been deleted. MODIFIED: One or more
    resource properties differ from their expected values (as defined in the stack template and any values specified as
    template parameters). IN_SYNC: The resource's actual configuration matches its expected template configuration.
    NOT_CHECKED: CloudFormation does not currently return this value. UNKNOWN: CloudFormation could not run drift
    detection for the resource. See the DriftSta"""

    timestamp: RFC3339DateTime = Field(alias="Timestamp")
    """Time at which CloudFormation performed drift detection on the stack resource."""

    module_info: Optional[ModuleInfo] = Field(default=UNSET, alias="ModuleInfo")
    drift_status_reason: Optional[str] = Field(default=UNSET, alias="DriftStatusReason")
    """The reason for the drift status."""


class StackResourceDriftDict(TypedDict):
    stack_id: str
    logical_resource_id: str
    physical_resource_id: NotRequired[str]
    physical_resource_id_context: NotRequired[list[PhysicalResourceIdContextKeyValuePairDict]]
    resource_type: str
    expected_properties: NotRequired[str]
    actual_properties: NotRequired[str]
    property_differences: NotRequired[list[PropertyDifferenceDict]]
    stack_resource_drift_status: StackResourceDriftStatusOrStr
    timestamp: RFC3339DateTime
    module_info: NotRequired[ModuleInfoDict]
    drift_status_reason: NotRequired[str]
