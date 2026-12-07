from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class StackDefinition(SdkBaseModel):
    stack_name: Optional[str] = Field(default=UNSET, alias="StackName")
    """The name associated with the stack."""

    template_body: Optional[str] = Field(default=UNSET, alias="TemplateBody")
    """The file path for the stack template file."""

    template_url: Optional[str] = Field(default=UNSET, alias="TemplateURL")
    """The desired final state of the stack template."""


class StackDefinitionDict(TypedDict):
    stack_name: NotRequired[str]
    template_body: NotRequired[str]
    template_url: NotRequired[str]
