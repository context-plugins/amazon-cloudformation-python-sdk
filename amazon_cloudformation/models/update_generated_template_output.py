from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UpdateGeneratedTemplateOutput(SdkBaseModel):
    generated_template_id: Optional[str] = Field(default=UNSET, alias="GeneratedTemplateId")
    """The Amazon Resource Name (ARN) of the generated template. The format is
    arn:${Partition}:cloudformation:${Region}:${Account}:generatedtemplate/${Id}. For example,
    arn:aws:cloudformation:us-east-1:123456789012:generatedtemplate/2e8465c1-9a80-43ea-a3a3-4f2d692fe6dc ."""


class UpdateGeneratedTemplateOutputDict(TypedDict):
    generated_template_id: NotRequired[str]
