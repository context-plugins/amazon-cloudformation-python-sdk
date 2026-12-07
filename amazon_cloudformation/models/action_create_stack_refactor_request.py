from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .resource_mapping_aws_cloud_formation_stack_refactor_api import (
    ResourceMappingAwsCloudFormationStackRefactorApi,
    ResourceMappingAwsCloudFormationStackRefactorApiDict,
)
from .stack_definition import StackDefinition, StackDefinitionDict


class ActionCreateStackRefactorRequest(SdkBaseModel):
    action: Literal["CreateStackRefactor"] = Field(default="CreateStackRefactor", alias="Action")
    version: Literal["2010-05-15"] = Field(default="2010-05-15", alias="Version")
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


class ActionCreateStackRefactorRequestDict(TypedDict):
    action: Literal["CreateStackRefactor"]
    version: Literal["2010-05-15"]
    description: NotRequired[str]
    enable_stack_creation: NotRequired[bool]
    resource_mappings: NotRequired[list[ResourceMappingAwsCloudFormationStackRefactorApiDict]]
    stack_definitions: list[StackDefinitionDict]
