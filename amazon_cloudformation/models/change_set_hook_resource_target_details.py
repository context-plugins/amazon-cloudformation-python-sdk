from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.resource_action import ResourceActionOrStr


class ChangeSetHookResourceTargetDetails(SdkBaseModel):
    logical_resource_id: Optional[str] = Field(default=UNSET, alias="LogicalResourceId")
    """The resource's logical ID, which is defined in the stack's template."""

    resource_type: Optional[str] = Field(default=UNSET, alias="ResourceType")
    """The type of CloudFormation resource, such as AWS::S3::Bucket."""

    resource_action: Optional[ResourceActionOrStr] = Field(default=UNSET, alias="ResourceAction")
    """Specifies the action of the resource."""


class ChangeSetHookResourceTargetDetailsDict(TypedDict):
    logical_resource_id: NotRequired[str]
    resource_type: NotRequired[str]
    resource_action: NotRequired[ResourceActionOrStr]
