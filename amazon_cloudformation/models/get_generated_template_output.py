from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_aws_cloud_formation_generated_template_api import StatusAwsCloudFormationGeneratedTemplateApiOrStr


class GetGeneratedTemplateOutput(SdkBaseModel):
    status: Optional[StatusAwsCloudFormationGeneratedTemplateApiOrStr] = Field(default=UNSET, alias="Status")
    """The status of the template generation. Supported values are: CreatePending - the creation of the template is
    pending. CreateInProgress - the creation of the template is in progress. DeletePending - the deletion of the
    template is pending. DeleteInProgress - the deletion of the template is in progress. UpdatePending - the update of
    the template is pending. UpdateInProgress - the update of the template is in progress. Failed - the template
    operation failed. Complete - the template operation is complete."""

    template_body: Optional[str] = Field(default=UNSET, alias="TemplateBody")
    """The template body of the generated template, in the language specified by the Language parameter."""


class GetGeneratedTemplateOutputDict(TypedDict):
    status: NotRequired[StatusAwsCloudFormationGeneratedTemplateApiOrStr]
    template_body: NotRequired[str]
