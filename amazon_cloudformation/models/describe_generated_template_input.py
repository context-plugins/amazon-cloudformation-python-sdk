from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DescribeGeneratedTemplateInput(SdkBaseModel):
    generated_template_name: str = Field(alias="GeneratedTemplateName")
    """The name or Amazon Resource Name (ARN) of a generated template."""


class DescribeGeneratedTemplateInputDict(TypedDict):
    generated_template_name: str
