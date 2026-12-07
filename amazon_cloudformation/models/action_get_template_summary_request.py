from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.call_as_variant_lzhhnh import CallAsVariantLzhhnhOrStr
from .template_summary_config import TemplateSummaryConfig, TemplateSummaryConfigDict


class ActionGetTemplateSummaryRequest(SdkBaseModel):
    action: Literal["GetTemplateSummary"] = Field(default="GetTemplateSummary", alias="Action")
    version: Literal["2010-05-15"] = Field(default="2010-05-15", alias="Version")
    template_body: Optional[str] = Field(default=UNSET, alias="TemplateBody")
    """Structure that contains the template body with a minimum length of 1 byte and a maximum length of 51,200 bytes.
    Conditional: You must specify only one of the following parameters: StackName, StackSetName, TemplateBody, or
    TemplateURL."""

    template_url: Optional[str] = Field(default=UNSET, alias="TemplateURL")
    """The URL of a file that contains the template body. The URL must point to a template (max size: 1 MB) that's
    located in an Amazon S3 bucket or a Systems Manager document. The location for an Amazon S3 bucket must start with
    https://. Conditional: You must specify only one of the following parameters: StackName, StackSetName, TemplateBody,
    or TemplateURL."""

    stack_name: Optional[str] = Field(default=UNSET, alias="StackName")
    """The name or the stack ID that's associated with the stack, which aren't always interchangeable. For running
    stacks, you can specify either the stack's name or its unique stack ID. For deleted stack, you must specify the
    unique stack ID. Conditional: You must specify only one of the following parameters: StackName, StackSetName,
    TemplateBody, or TemplateURL."""

    stack_set_name: Optional[str] = Field(default=UNSET, alias="StackSetName")
    """The name or unique ID of the StackSet from which the stack was created. Conditional: You must specify only one of
    the following parameters: StackName, StackSetName, TemplateBody, or TemplateURL."""

    call_as: Optional[CallAsVariantLzhhnhOrStr] = Field(default=UNSET, alias="CallAs")
    """[Service-managed permissions] Specifies whether you are acting as an account administrator in the organization's
    management account or as a delegated administrator in a member account. By default, SELF is specified. Use SELF for
    StackSets with self-managed permissions. If you are signed in to the management account, specify SELF. If you are
    signed in to a delegated administrator account, specify DELEGATED_ADMIN. Your Amazon Web Services account must be
    registered as a delegated administrator in the management account. For more information, see Register a delegated
    administrator in the CloudFor"""

    template_summary_config: Optional[TemplateSummaryConfig] = Field(default=UNSET, alias="TemplateSummaryConfig")


class ActionGetTemplateSummaryRequestDict(TypedDict):
    action: Literal["GetTemplateSummary"]
    version: Literal["2010-05-15"]
    template_body: NotRequired[str]
    template_url: NotRequired[str]
    stack_name: NotRequired[str]
    stack_set_name: NotRequired[str]
    call_as: NotRequired[CallAsVariantLzhhnhOrStr]
    template_summary_config: NotRequired[TemplateSummaryConfigDict]
