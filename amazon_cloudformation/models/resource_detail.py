from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.resource_status import ResourceStatusOrStr
from .warning_detail import WarningDetail, WarningDetailDict


class ResourceDetail(SdkBaseModel):
    resource_type: Optional[str] = Field(default=UNSET, alias="ResourceType")
    """The type of the resource, such as AWS::DynamoDB::Table. For the list of supported resources, see Resource type
    support for imports and drift detection In the CloudFormation User Guide"""

    logical_resource_id: Optional[str] = Field(default=UNSET, alias="LogicalResourceId")
    """The logical id for this resource in the final generated template."""

    resource_identifier: Optional[dict[str, str]] = Field(default=UNSET, alias="ResourceIdentifier")
    """A list of up to 256 key-value pairs that identifies the resource in the generated template. The key is the name
    of one of the primary identifiers for the resource. (Primary identifiers are specified in the primaryIdentifier list
    in the resource schema.) The value is the value of that primary identifier. For example, for a AWS::DynamoDB::Table
    resource, the primary identifiers is TableName so the key-value pair could be "TableName": "MyDDBTable". For more
    information, see primaryIdentifier in the CloudFormation Command Line Interface (CLI) User Guide."""

    resource_status: Optional[ResourceStatusOrStr] = Field(default=UNSET, alias="ResourceStatus")
    """Status of the processing of a resource in a generated template. InProgress The resource processing is still in
    progress. Complete The resource processing is complete. Pending The resource processing is pending. Failed The
    resource processing has failed."""

    resource_status_reason: Optional[str] = Field(default=UNSET, alias="ResourceStatusReason")
    """The reason for the resource detail, providing more information if a failure happened."""

    warnings: Optional[list[WarningDetail]] = Field(default=UNSET, alias="Warnings")
    """The warnings generated for this resource."""


class ResourceDetailDict(TypedDict):
    resource_type: NotRequired[str]
    logical_resource_id: NotRequired[str]
    resource_identifier: NotRequired[dict[str, str]]
    resource_status: NotRequired[ResourceStatusOrStr]
    resource_status_reason: NotRequired[str]
    warnings: NotRequired[list[WarningDetailDict]]
