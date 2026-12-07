from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ScannedResource(SdkBaseModel):
    resource_type: Optional[str] = Field(default=UNSET, alias="ResourceType")
    """The type of the resource, such as AWS::DynamoDB::Table. For the list of supported resources, see Resource type
    support for imports and drift detection In the CloudFormation User Guide"""

    resource_identifier: Optional[dict[str, str]] = Field(default=UNSET, alias="ResourceIdentifier")
    """A list of up to 256 key-value pairs that identifies for the scanned resource. The key is the name of one of the
    primary identifiers for the resource. (Primary identifiers are specified in the primaryIdentifier list in the
    resource schema.) The value is the value of that primary identifier. For example, for a AWS::DynamoDB::Table
    resource, the primary identifiers is TableName so the key-value pair could be "TableName": "MyDDBTable". For more
    information, see primaryIdentifier in the CloudFormation Command Line Interface (CLI) User Guide."""

    managed_by_stack: Optional[bool] = Field(default=UNSET, alias="ManagedByStack")
    """If true, the resource is managed by a CloudFormation stack."""


class ScannedResourceDict(TypedDict):
    resource_type: NotRequired[str]
    resource_identifier: NotRequired[dict[str, str]]
    managed_by_stack: NotRequired[bool]
