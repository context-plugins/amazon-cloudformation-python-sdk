from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_aws_cloud_formation_generated_template_api import StatusAwsCloudFormationGeneratedTemplateApiOrStr


class TemplateSummary(SdkBaseModel):
    generated_template_id: Optional[str] = Field(default=UNSET, alias="GeneratedTemplateId")
    """The Amazon Resource Name (ARN) of the generated template. The format is
    arn:${Partition}:cloudformation:${Region}:${Account}:generatedtemplate/${Id}. For example,
    arn:aws:cloudformation:us-east-1:123456789012:generatedtemplate/2e8465c1-9a80-43ea-a3a3-4f2d692fe6dc ."""

    generated_template_name: Optional[str] = Field(default=UNSET, alias="GeneratedTemplateName")
    """The name of the generated template."""

    status: Optional[StatusAwsCloudFormationGeneratedTemplateApiOrStr] = Field(default=UNSET, alias="Status")
    """The status of the template generation. Supported values are: CreatePending - the creation of the template is
    pending. CreateInProgress - the creation of the template is in progress. DeletePending - the deletion of the
    template is pending. DeleteInProgress - the deletion of the template is in progress. UpdatePending - the update of
    the template is pending. UpdateInProgress - the update of the template is in progress. Failed - the template
    operation failed. Complete - the template operation is complete."""

    status_reason: Optional[str] = Field(default=UNSET, alias="StatusReason")
    """The reason for the current template generation status. This will provide more details if a failure happened."""

    creation_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreationTime")
    """The time the generated template was created."""

    last_updated_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastUpdatedTime")
    """The time the generated template was last updated."""

    number_of_resources: Optional[int] = Field(default=UNSET, alias="NumberOfResources")
    """The number of resources in the generated template. This is a total of resources in pending, in-progress,
    completed, and failed states."""


class TemplateSummaryDict(TypedDict):
    generated_template_id: NotRequired[str]
    generated_template_name: NotRequired[str]
    status: NotRequired[StatusAwsCloudFormationGeneratedTemplateApiOrStr]
    status_reason: NotRequired[str]
    creation_time: NotRequired[RFC3339DateTime]
    last_updated_time: NotRequired[RFC3339DateTime]
    number_of_resources: NotRequired[int]
