from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.resource_status_aws_cloud_formation_operations_api import ResourceStatusAwsCloudFormationOperationsApiOrStr
from .module_info import ModuleInfo, ModuleInfoDict
from .stack_resource_drift_information import StackResourceDriftInformation, StackResourceDriftInformationDict


class StackResourceDetail(SdkBaseModel):
    stack_name: Optional[str] = Field(default=UNSET, alias="StackName")
    """The name associated with the stack."""

    stack_id: Optional[str] = Field(default=UNSET, alias="StackId")
    """Unique identifier of the stack."""

    logical_resource_id: str = Field(alias="LogicalResourceId")
    """The logical name of the resource specified in the template."""

    physical_resource_id: Optional[str] = Field(default=UNSET, alias="PhysicalResourceId")
    """The name or unique identifier that corresponds to a physical instance ID of a resource supported by
    CloudFormation."""

    resource_type: str = Field(alias="ResourceType")
    """Type of resource. For more information, see Amazon Web Services resource and property types reference in the
    CloudFormation User Guide."""

    last_updated_timestamp: RFC3339DateTime = Field(alias="LastUpdatedTimestamp")
    """Time the status was updated."""

    resource_status: ResourceStatusAwsCloudFormationOperationsApiOrStr = Field(alias="ResourceStatus")
    """Current status of the resource."""

    resource_status_reason: Optional[str] = Field(default=UNSET, alias="ResourceStatusReason")
    """Success/failure message associated with the resource."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """User defined description associated with the resource."""

    metadata: Optional[str] = Field(default=UNSET, alias="Metadata")
    """The content of the Metadata attribute declared for the resource. For more information, see Metadata attribute in
    the CloudFormation User Guide."""

    drift_information: Optional[StackResourceDriftInformation] = Field(default=UNSET, alias="DriftInformation")
    module_info: Optional[ModuleInfo] = Field(default=UNSET, alias="ModuleInfo")


class StackResourceDetailDict(TypedDict):
    stack_name: NotRequired[str]
    stack_id: NotRequired[str]
    logical_resource_id: str
    physical_resource_id: NotRequired[str]
    resource_type: str
    last_updated_timestamp: RFC3339DateTime
    resource_status: ResourceStatusAwsCloudFormationOperationsApiOrStr
    resource_status_reason: NotRequired[str]
    description: NotRequired[str]
    metadata: NotRequired[str]
    drift_information: NotRequired[StackResourceDriftInformationDict]
    module_info: NotRequired[ModuleInfoDict]
