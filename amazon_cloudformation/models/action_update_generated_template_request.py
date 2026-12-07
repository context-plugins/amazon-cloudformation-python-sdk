from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .resource_definition import ResourceDefinition, ResourceDefinitionDict
from .template_configuration import TemplateConfiguration, TemplateConfigurationDict


class ActionUpdateGeneratedTemplateRequest(SdkBaseModel):
    action: Literal["UpdateGeneratedTemplate"] = Field(default="UpdateGeneratedTemplate", alias="Action")
    version: Literal["2010-05-15"] = Field(default="2010-05-15", alias="Version")
    generated_template_name: str = Field(alias="GeneratedTemplateName")
    """The name or Amazon Resource Name (ARN) of a generated template."""

    new_generated_template_name: Optional[str] = Field(default=UNSET, alias="NewGeneratedTemplateName")
    """An optional new name to assign to the generated template."""

    add_resources: Optional[list[ResourceDefinition]] = Field(default=UNSET, alias="AddResources")
    """An optional list of resources to be added to the generated template."""

    remove_resources: Optional[list[str]] = Field(default=UNSET, alias="RemoveResources")
    """A list of logical ids for resources to remove from the generated template."""

    refresh_all_resources: Optional[bool] = Field(default=UNSET, alias="RefreshAllResources")
    """If true, update the resource properties in the generated template with their current live state. This feature is
    useful when the resource properties in your generated a template does not reflect the live state of the resource
    properties. This happens when a user update the resource properties after generating a template."""

    template_configuration: Optional[TemplateConfiguration] = Field(default=UNSET, alias="TemplateConfiguration")


class ActionUpdateGeneratedTemplateRequestDict(TypedDict):
    action: Literal["UpdateGeneratedTemplate"]
    version: Literal["2010-05-15"]
    generated_template_name: str
    new_generated_template_name: NotRequired[str]
    add_resources: NotRequired[list[ResourceDefinitionDict]]
    remove_resources: NotRequired[list[str]]
    refresh_all_resources: NotRequired[bool]
    template_configuration: NotRequired[TemplateConfigurationDict]
