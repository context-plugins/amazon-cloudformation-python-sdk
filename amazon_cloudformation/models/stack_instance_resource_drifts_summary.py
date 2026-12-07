from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.stack_resource_drift_status_stack_instance_resource_drifts_summary import (
    StackResourceDriftStatusStackInstanceResourceDriftsSummaryOrStr,
)
from .physical_resource_id_context_key_value_pair import (
    PhysicalResourceIdContextKeyValuePair,
    PhysicalResourceIdContextKeyValuePairDict,
)
from .property_difference import PropertyDifference, PropertyDifferenceDict


class StackInstanceResourceDriftsSummary(SdkBaseModel):
    stack_id: str = Field(alias="StackId")
    """The ID of the stack instance."""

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
    """Type of resource. For more information, see Amazon Web Services resource and property types reference in the
    CloudFormation User Guide."""

    property_differences: Optional[list[PropertyDifference]] = Field(default=UNSET, alias="PropertyDifferences")
    """Status of the actual configuration of the resource compared to its expected configuration. These will be present
    only for resources whose StackInstanceResourceDriftStatus is MODIFIED."""

    stack_resource_drift_status: StackResourceDriftStatusStackInstanceResourceDriftsSummaryOrStr = Field(
        alias="StackResourceDriftStatus"
    )
    """The drift status of the resource in a stack instance. DELETED: The resource differs from its expected template
    configuration in that the resource has been deleted. MODIFIED: One or more resource properties differ from their
    expected template values. IN_SYNC: The resource's actual configuration matches its expected template configuration.
    NOT_CHECKED: CloudFormation doesn't currently return this value."""

    timestamp: RFC3339DateTime = Field(alias="Timestamp")
    """Time at which the stack instance drift detection operation was initiated."""


class StackInstanceResourceDriftsSummaryDict(TypedDict):
    stack_id: str
    logical_resource_id: str
    physical_resource_id: NotRequired[str]
    physical_resource_id_context: NotRequired[list[PhysicalResourceIdContextKeyValuePairDict]]
    resource_type: str
    property_differences: NotRequired[list[PropertyDifferenceDict]]
    stack_resource_drift_status: StackResourceDriftStatusStackInstanceResourceDriftsSummaryOrStr
    timestamp: RFC3339DateTime
