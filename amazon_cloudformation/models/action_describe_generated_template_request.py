from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ActionDescribeGeneratedTemplateRequest(SdkBaseModel):
    action: Literal["DescribeGeneratedTemplate"] = Field(default="DescribeGeneratedTemplate", alias="Action")
    version: Literal["2010-05-15"] = Field(default="2010-05-15", alias="Version")
    generated_template_name: str = Field(alias="GeneratedTemplateName")
    """The name or Amazon Resource Name (ARN) of a generated template."""


class ActionDescribeGeneratedTemplateRequestDict(TypedDict):
    action: Literal["DescribeGeneratedTemplate"]
    version: Literal["2010-05-15"]
    generated_template_name: str
