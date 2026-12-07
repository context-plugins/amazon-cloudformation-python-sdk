from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.action_stack_refactor_action import ActionStackRefactorActionOrStr
from .enums.detection import DetectionOrStr
from .enums.entity import EntityOrStr
from .resource_mapping import ResourceMapping, ResourceMappingDict
from .tag_model import TagModel, TagModelDict


class StackRefactorAction(SdkBaseModel):
    action: Optional[ActionStackRefactorActionOrStr] = Field(default=UNSET, alias="Action")
    """The action that CloudFormation takes on the stack."""

    entity: Optional[EntityOrStr] = Field(default=UNSET, alias="Entity")
    """The type that will be evaluated in the StackRefactorAction. The following are potential Entity types: Stack
    Resource"""

    physical_resource_id: Optional[str] = Field(default=UNSET, alias="PhysicalResourceId")
    """The name or unique identifier associated with the physical instance of the resource."""

    resource_identifier: Optional[str] = Field(default=UNSET, alias="ResourceIdentifier")
    """A key-value pair that identifies the target resource. The key is an identifier property (for example, BucketName
    for AWS::S3::Bucket resources) and the value is the actual property value (for example, MyS3Bucket)."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description to help you identify the refactor."""

    detection: Optional[DetectionOrStr] = Field(default=UNSET, alias="Detection")
    """The detection type is one of the following: Auto: CloudFormation figured out the mapping on its own. Manual: The
    customer provided the mapping in the ResourceMapping parameter."""

    detection_reason: Optional[str] = Field(default=UNSET, alias="DetectionReason")
    """The description of the detection type."""

    tag_resources: Optional[list[TagModel]] = Field(default=UNSET, alias="TagResources")
    """Assigns one or more tags to specified resources."""

    untag_resources: Optional[list[str]] = Field(default=UNSET, alias="UntagResources")
    """Removes one or more tags to specified resources."""

    resource_mapping: Optional[ResourceMapping] = Field(default=UNSET, alias="ResourceMapping")


class StackRefactorActionDict(TypedDict):
    action: NotRequired[ActionStackRefactorActionOrStr]
    entity: NotRequired[EntityOrStr]
    physical_resource_id: NotRequired[str]
    resource_identifier: NotRequired[str]
    description: NotRequired[str]
    detection: NotRequired[DetectionOrStr]
    detection_reason: NotRequired[str]
    tag_resources: NotRequired[list[TagModelDict]]
    untag_resources: NotRequired[list[str]]
    resource_mapping: NotRequired[ResourceMappingDict]
