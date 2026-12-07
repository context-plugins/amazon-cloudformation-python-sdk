from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ScannedResourceIdentifier(SdkBaseModel):
    resource_type: str = Field(alias="ResourceType")
    """The type of the resource, such as AWS::DynamoDB::Table. For the list of supported resources, see Resource type
    support for imports and drift detection In the CloudFormation User Guide."""

    resource_identifier: dict[str, str] = Field(alias="ResourceIdentifier")
    """A list of up to 256 key-value pairs that identifies the scanned resource. The key is the name of one of the
    primary identifiers for the resource. (Primary identifiers are specified in the primaryIdentifier list in the
    resource schema.) The value is the value of that primary identifier. For example, for a AWS::DynamoDB::Table
    resource, the primary identifiers is TableName so the key-value pair could be "TableName": "MyDDBTable". For more
    information, see primaryIdentifier in the CloudFormation Command Line Interface (CLI) User Guide."""


class ScannedResourceIdentifierDict(TypedDict):
    resource_type: str
    resource_identifier: dict[str, str]
