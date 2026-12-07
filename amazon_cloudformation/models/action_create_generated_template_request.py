from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .resource_definition import ResourceDefinition, ResourceDefinitionDict
from .template_configuration import TemplateConfiguration, TemplateConfigurationDict


class ActionCreateGeneratedTemplateRequest(SdkBaseModel):
    action: Literal["CreateGeneratedTemplate"] = Field(default="CreateGeneratedTemplate", alias="Action")
    version: Literal["2010-05-15"] = Field(default="2010-05-15", alias="Version")
    resources: Optional[list[ResourceDefinition]] = Field(default=UNSET, alias="Resources")
    """An optional list of resources to be included in the generated template. If no resources are specified,the
    template will be created without any resources. Resources can be added to the template using the
    UpdateGeneratedTemplate API action."""

    generated_template_name: str = Field(alias="GeneratedTemplateName")
    """The name assigned to the generated template."""

    stack_name: Optional[str] = Field(default=UNSET, alias="StackName")
    """An optional name or ARN of a stack to use as the base stack for the generated template."""

    template_configuration: Optional[TemplateConfiguration] = Field(default=UNSET, alias="TemplateConfiguration")


class ActionCreateGeneratedTemplateRequestDict(TypedDict):
    action: Literal["CreateGeneratedTemplate"]
    version: Literal["2010-05-15"]
    resources: NotRequired[list[ResourceDefinitionDict]]
    generated_template_name: str
    stack_name: NotRequired[str]
    template_configuration: NotRequired[TemplateConfigurationDict]
