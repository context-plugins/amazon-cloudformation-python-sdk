from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .parameter import Parameter, ParameterDict


class ActionEstimateTemplateCostRequest(SdkBaseModel):
    action: Literal["EstimateTemplateCost"] = Field(default="EstimateTemplateCost", alias="Action")
    version: Literal["2010-05-15"] = Field(default="2010-05-15", alias="Version")
    template_body: Optional[str] = Field(default=UNSET, alias="TemplateBody")
    """Structure that contains the template body with a minimum length of 1 byte and a maximum length of 51,200 bytes.
    Conditional: You must pass TemplateBody or TemplateURL. If both are passed, only TemplateBody is used."""

    template_url: Optional[str] = Field(default=UNSET, alias="TemplateURL")
    """The URL of a file that contains the template body. The URL must point to a template that's located in an Amazon
    S3 bucket or a Systems Manager document. The location for an Amazon S3 bucket must start with https://. URLs from S3
    static websites are not supported. Conditional: You must pass TemplateURL or TemplateBody. If both are passed, only
    TemplateBody is used."""

    parameters: Optional[list[Parameter]] = Field(default=UNSET, alias="Parameters")
    """A list of Parameter structures that specify input parameters."""


class ActionEstimateTemplateCostRequestDict(TypedDict):
    action: Literal["EstimateTemplateCost"]
    version: Literal["2010-05-15"]
    template_body: NotRequired[str]
    template_url: NotRequired[str]
    parameters: NotRequired[list[ParameterDict]]
