from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.capability import CapabilityOrStr
from .template_parameter import TemplateParameter, TemplateParameterDict


class ValidateTemplateOutput(SdkBaseModel):
    parameters: Optional[list[TemplateParameter]] = Field(default=UNSET, alias="Parameters")
    """A list of TemplateParameter structures."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description found within the template."""

    capabilities: Optional[list[CapabilityOrStr]] = Field(default=UNSET, alias="Capabilities")
    """The capabilities found within the template. If your template contains IAM resources, you must specify the
    CAPABILITY_IAM or CAPABILITY_NAMED_IAM value for this parameter when you use the CreateStack or UpdateStack actions
    with your template; otherwise, those actions return an InsufficientCapabilities error. For more information, see
    Acknowledging IAM resources in CloudFormation templates."""

    capabilities_reason: Optional[str] = Field(default=UNSET, alias="CapabilitiesReason")
    """The list of resources that generated the values in the Capabilities response element."""

    declared_transforms: Optional[list[str]] = Field(default=UNSET, alias="DeclaredTransforms")
    """A list of the transforms that are declared in the template."""


class ValidateTemplateOutputDict(TypedDict):
    parameters: NotRequired[list[TemplateParameterDict]]
    description: NotRequired[str]
    capabilities: NotRequired[list[CapabilityOrStr]]
    capabilities_reason: NotRequired[str]
    declared_transforms: NotRequired[list[str]]
