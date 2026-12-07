from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .resource_mapping_aws_cloud_formation_stack_refactor_api import (
    ResourceMappingAwsCloudFormationStackRefactorApi,
    ResourceMappingAwsCloudFormationStackRefactorApiDict,
)
from .stack_definition import StackDefinition, StackDefinitionDict


class CreateStackRefactorInput(SdkBaseModel):
    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description to help you identify the stack refactor."""

    enable_stack_creation: Optional[bool] = Field(default=UNSET, alias="EnableStackCreation")
    """Determines if a new stack is created with the refactor."""

    resource_mappings: Optional[list[ResourceMappingAwsCloudFormationStackRefactorApi]] = Field(
        default=UNSET, alias="ResourceMappings"
    )
    """The mappings for the stack resource Source and stack resource Destination."""

    stack_definitions: list[StackDefinition] = Field(alias="StackDefinitions")
    """The stacks being refactored."""


class CreateStackRefactorInputDict(TypedDict):
    description: NotRequired[str]
    enable_stack_creation: NotRequired[bool]
    resource_mappings: NotRequired[list[ResourceMappingAwsCloudFormationStackRefactorApiDict]]
    stack_definitions: list[StackDefinitionDict]
