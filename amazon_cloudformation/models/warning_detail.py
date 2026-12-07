from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type_aws_cloud_formation_generated_template_api import TypeAwsCloudFormationGeneratedTemplateApiOrStr
from .warning_property import WarningProperty, WarningPropertyDict


class WarningDetail(SdkBaseModel):
    type_: Optional[TypeAwsCloudFormationGeneratedTemplateApiOrStr] = Field(default=UNSET, alias="Type")
    """The type of this warning. For more information, see Resolve write-only properties in the CloudFormation User
    Guide. MUTUALLY_EXCLUSIVE_PROPERTIES - The resource requires mutually-exclusive write-only properties. The IaC
    generator selects one set of mutually exclusive properties and converts the included properties into parameters. The
    parameter names have a suffix OneOf and the parameter descriptions indicate that the corresponding property can be
    replaced with other exclusive properties. UNSUPPORTED_PROPERTIES - Unsupported properties are present in the
    resource. One example of unsupported pr"""

    properties: Optional[list[WarningProperty]] = Field(default=UNSET, alias="Properties")
    """The properties of the resource that are impacted by this warning."""


class WarningDetailDict(TypedDict):
    type_: NotRequired[TypeAwsCloudFormationGeneratedTemplateApiOrStr]
    properties: NotRequired[list[WarningPropertyDict]]
