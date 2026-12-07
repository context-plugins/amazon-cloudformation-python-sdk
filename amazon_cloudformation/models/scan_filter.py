from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ScanFilter(SdkBaseModel):
    types: Optional[list[str]] = Field(default=UNSET, alias="Types")
    """An array of strings where each string represents an Amazon Web Services resource type you want to scan. Each
    string defines the resource type using the format AWS::ServiceName::ResourceType, for example, AWS::DynamoDB::Table.
    For the full list of supported resource types, see the Resource type support table in the CloudFormation User Guide.
    To scan all resource types within a service, you can use a wildcard, represented by an asterisk (*). You can place
    an asterisk at only the end of the string, for example, AWS::S3::*."""


class ScanFilterDict(TypedDict):
    types: NotRequired[list[str]]
