from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionValidateTemplateRequest(SdkBaseModel):
    action: Literal["ValidateTemplate"] = Field(default="ValidateTemplate", alias="Action")
    version: Literal["2010-05-15"] = Field(default="2010-05-15", alias="Version")
    template_body: Optional[str] = Field(default=UNSET, alias="TemplateBody")
    """Structure that contains the template body with a minimum length of 1 byte and a maximum length of 51,200 bytes.
    Conditional: You must pass TemplateURL or TemplateBody. If both are passed, only TemplateBody is used."""

    template_url: Optional[str] = Field(default=UNSET, alias="TemplateURL")
    """The URL of a file that contains the template body. The URL must point to a template (max size: 1 MB) that is
    located in an Amazon S3 bucket or a Systems Manager document. The location for an Amazon S3 bucket must start with
    https://. Conditional: You must pass TemplateURL or TemplateBody. If both are passed, only TemplateBody is used."""


class ActionValidateTemplateRequestDict(TypedDict):
    action: Literal["ValidateTemplate"]
    version: Literal["2010-05-15"]
    template_body: NotRequired[str]
    template_url: NotRequired[str]
