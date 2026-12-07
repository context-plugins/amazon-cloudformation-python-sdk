from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.capability import CapabilityOrStr
from .parameter_declaration import ParameterDeclaration, ParameterDeclarationDict
from .resource_identifier_summary import ResourceIdentifierSummary, ResourceIdentifierSummaryDict
from .warnings import Warnings, WarningsDict


class GetTemplateSummaryOutput(SdkBaseModel):
    parameters: Optional[list[ParameterDeclaration]] = Field(default=UNSET, alias="Parameters")
    """A list of parameter declarations that describe various properties for each parameter."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The value that's defined in the Description property of the template."""

    capabilities: Optional[list[CapabilityOrStr]] = Field(default=UNSET, alias="Capabilities")
    """The capabilities found within the template. If your template contains IAM resources, you must specify the
    CAPABILITY_IAM or CAPABILITY_NAMED_IAM value for this parameter when you use the CreateStack or UpdateStack actions
    with your template; otherwise, those actions return an InsufficientCapabilities error. For more information, see
    Acknowledging IAM resources in CloudFormation templates."""

    capabilities_reason: Optional[str] = Field(default=UNSET, alias="CapabilitiesReason")
    """The list of resources that generated the values in the Capabilities response element."""

    resource_types: Optional[list[str]] = Field(default=UNSET, alias="ResourceTypes")
    """A list of all the template resource types that are defined in the template, such as AWS::EC2::Instance,
    AWS::Dynamo::Table, and Custom::MyCustomInstance."""

    version: Optional[str] = Field(default=UNSET, alias="Version")
    """The Amazon Web Services template format version, which identifies the capabilities of the template."""

    metadata: Optional[str] = Field(default=UNSET, alias="Metadata")
    """The value that's defined for the Metadata property of the template."""

    declared_transforms: Optional[list[str]] = Field(default=UNSET, alias="DeclaredTransforms")
    """A list of the transforms that are declared in the template."""

    resource_identifier_summaries: Optional[list[ResourceIdentifierSummary]] = Field(
        default=UNSET, alias="ResourceIdentifierSummaries"
    )
    """A list of resource identifier summaries that describe the target resources of an import operation and the
    properties you can provide during the import to identify the target resources. For example, BucketName is a possible
    identifier property for an AWS::S3::Bucket resource."""

    warnings: Optional[Warnings] = Field(default=UNSET, alias="Warnings")


class GetTemplateSummaryOutputDict(TypedDict):
    parameters: NotRequired[list[ParameterDeclarationDict]]
    description: NotRequired[str]
    capabilities: NotRequired[list[CapabilityOrStr]]
    capabilities_reason: NotRequired[str]
    resource_types: NotRequired[list[str]]
    version: NotRequired[str]
    metadata: NotRequired[str]
    declared_transforms: NotRequired[list[str]]
    resource_identifier_summaries: NotRequired[list[ResourceIdentifierSummaryDict]]
    warnings: NotRequired[WarningsDict]
