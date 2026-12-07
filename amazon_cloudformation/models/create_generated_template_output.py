from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateGeneratedTemplateOutput(SdkBaseModel):
    generated_template_id: Optional[str] = Field(default=UNSET, alias="GeneratedTemplateId")
    """The ID of the generated template."""


class CreateGeneratedTemplateOutputDict(TypedDict):
    generated_template_id: NotRequired[str]
