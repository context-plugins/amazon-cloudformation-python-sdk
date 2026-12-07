from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ResourceIdentifierSummary(SdkBaseModel):
    resource_type: Optional[str] = Field(default=UNSET, alias="ResourceType")
    """The template resource type of the target resources, such as AWS::S3::Bucket."""

    logical_resource_ids: Optional[list[str]] = Field(default=UNSET, alias="LogicalResourceIds")
    """The logical IDs of the target resources of the specified ResourceType, as defined in the import template."""

    resource_identifiers: Optional[list[str]] = Field(default=UNSET, alias="ResourceIdentifiers")
    """The resource properties you can provide during the import to identify your target resources. For example,
    BucketName is a possible identifier property for AWS::S3::Bucket resources."""


class ResourceIdentifierSummaryDict(TypedDict):
    resource_type: NotRequired[str]
    logical_resource_ids: NotRequired[list[str]]
    resource_identifiers: NotRequired[list[str]]
