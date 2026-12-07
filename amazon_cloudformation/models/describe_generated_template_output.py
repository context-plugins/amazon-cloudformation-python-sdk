from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_aws_cloud_formation_generated_template_api import StatusAwsCloudFormationGeneratedTemplateApiOrStr
from .resource_detail import ResourceDetail, ResourceDetailDict
from .template_configuration import TemplateConfiguration, TemplateConfigurationDict
from .template_progress import TemplateProgress, TemplateProgressDict


class DescribeGeneratedTemplateOutput(SdkBaseModel):
    generated_template_id: Optional[str] = Field(default=UNSET, alias="GeneratedTemplateId")
    """The Amazon Resource Name (ARN) of the generated template. The format is
    arn:${Partition}:cloudformation:${Region}:${Account}:generatedtemplate/${Id}. For example,
    arn:aws:cloudformation:us-east-1:123456789012:generatedtemplate/2e8465c1-9a80-43ea-a3a3-4f2d692fe6dc ."""

    generated_template_name: Optional[str] = Field(default=UNSET, alias="GeneratedTemplateName")
    """The name of the generated template."""

    resources: Optional[list[ResourceDetail]] = Field(default=UNSET, alias="Resources")
    """A list of objects describing the details of the resources in the template generation."""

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

    progress: Optional[TemplateProgress] = Field(default=UNSET, alias="Progress")
    stack_id: Optional[str] = Field(default=UNSET, alias="StackId")
    """The stack ARN of the base stack if a base stack was provided when generating the template."""

    template_configuration: Optional[TemplateConfiguration] = Field(default=UNSET, alias="TemplateConfiguration")
    total_warnings: Optional[int] = Field(default=UNSET, alias="TotalWarnings")
    """The number of warnings generated for this template. The warnings are found in the details of each of the
    resources in the template."""


class DescribeGeneratedTemplateOutputDict(TypedDict):
    generated_template_id: NotRequired[str]
    generated_template_name: NotRequired[str]
    resources: NotRequired[list[ResourceDetailDict]]
    status: NotRequired[StatusAwsCloudFormationGeneratedTemplateApiOrStr]
    status_reason: NotRequired[str]
    creation_time: NotRequired[RFC3339DateTime]
    last_updated_time: NotRequired[RFC3339DateTime]
    progress: NotRequired[TemplateProgressDict]
    stack_id: NotRequired[str]
    template_configuration: NotRequired[TemplateConfigurationDict]
    total_warnings: NotRequired[int]
