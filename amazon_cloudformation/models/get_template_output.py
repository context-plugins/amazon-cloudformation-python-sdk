from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.stages_available import StagesAvailableOrStr


class GetTemplateOutput(SdkBaseModel):
    template_body: Optional[str] = Field(default=UNSET, alias="TemplateBody")
    """Structure that contains the template body. CloudFormation returns the same template that was used when the stack
    was created."""

    stages_available: Optional[list[StagesAvailableOrStr]] = Field(default=UNSET, alias="StagesAvailable")
    """The stage of the template that you can retrieve. For stacks, the Original and Processed templates are always
    available. For change sets, the Original template is always available. After CloudFormation finishes creating the
    change set, the Processed template becomes available."""


class GetTemplateOutputDict(TypedDict):
    template_body: NotRequired[str]
    stages_available: NotRequired[list[StagesAvailableOrStr]]
