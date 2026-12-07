from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ResourceToImport(SdkBaseModel):
    resource_type: str = Field(alias="ResourceType")
    """The type of resource to import into your stack, such as AWS::S3::Bucket. For a list of supported resource types,
    see Resource type support for imports and drift detection in the CloudFormation User Guide."""

    logical_resource_id: str = Field(alias="LogicalResourceId")
    """The logical ID of the target resource as specified in the template."""

    resource_identifier: dict[str, str] = Field(alias="ResourceIdentifier")
    """A key-value pair that identifies the target resource. The key is an identifier property (for example, BucketName
    for AWS::S3::Bucket resources) and the value is the actual property value (for example, MyS3Bucket)."""


class ResourceToImportDict(TypedDict):
    resource_type: str
    logical_resource_id: str
    resource_identifier: dict[str, str]
