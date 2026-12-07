from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ResourceDefinition(SdkBaseModel):
    resource_type: str = Field(alias="ResourceType")
    """The type of the resource, such as AWS::DynamoDB::Table. For the list of supported resources, see Resource type
    support for imports and drift detection in the CloudFormation User Guide"""

    logical_resource_id: Optional[str] = Field(default=UNSET, alias="LogicalResourceId")
    """The logical resource id for this resource in the generated template."""

    resource_identifier: dict[str, str] = Field(alias="ResourceIdentifier")
    """A list of up to 256 key-value pairs that identifies the scanned resource. The key is the name of one of the
    primary identifiers for the resource. (Primary identifiers are specified in the primaryIdentifier list in the
    resource schema.) The value is the value of that primary identifier. For example, for a AWS::DynamoDB::Table
    resource, the primary identifiers is TableName so the key-value pair could be "TableName": "MyDDBTable". For more
    information, see primaryIdentifier in the CloudFormation Command Line Interface (CLI) User Guide."""


class ResourceDefinitionDict(TypedDict):
    resource_type: str
    logical_resource_id: NotRequired[str]
    resource_identifier: dict[str, str]
