from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.format import FormatOrStr


class ActionGetGeneratedTemplateRequest(SdkBaseModel):
    action: Literal["GetGeneratedTemplate"] = Field(default="GetGeneratedTemplate", alias="Action")
    version: Literal["2010-05-15"] = Field(default="2010-05-15", alias="Version")
    format: Optional[FormatOrStr] = Field(default=UNSET, alias="Format")
    """The language to use to retrieve for the generated template. Supported values are: JSON YAML"""

    generated_template_name: str = Field(alias="GeneratedTemplateName")
    """The name or Amazon Resource Name (ARN) of the generated template. The format is
    arn:${Partition}:cloudformation:${Region}:${Account}:generatedtemplate/${Id}. For example,
    arn:aws:cloudformation:us-east-1:123456789012:generatedtemplate/2e8465c1-9a80-43ea-a3a3-4f2d692fe6dc ."""


class ActionGetGeneratedTemplateRequestDict(TypedDict):
    action: Literal["GetGeneratedTemplate"]
    version: Literal["2010-05-15"]
    format: NotRequired[FormatOrStr]
    generated_template_name: str
