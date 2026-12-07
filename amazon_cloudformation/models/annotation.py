from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.severity_level import SeverityLevelOrStr
from .enums.status_annotation import StatusAnnotationOrStr


class Annotation(SdkBaseModel):
    annotation_name: Optional[str] = Field(default=UNSET, alias="AnnotationName")
    """An identifier for the evaluation logic that was used when invoking the Hook. For Control Tower, this is the
    control ID. For Guard, this is the rule ID. For Lambda and custom Hooks, this is a user-defined identifier."""

    status: Optional[StatusAnnotationOrStr] = Field(default=UNSET, alias="Status")
    """The status of the Hook invocation from the downstream service."""

    status_message: Optional[str] = Field(default=UNSET, alias="StatusMessage")
    """The explanation for the specific status assigned to this Hook invocation. For example, "Bucket does not block
    public access"."""

    remediation_message: Optional[str] = Field(default=UNSET, alias="RemediationMessage")
    """Suggests what to change if your Hook returns a FAILED status. For example, "Block public access to the
    bucket"."""

    remediation_link: Optional[str] = Field(default=UNSET, alias="RemediationLink")
    """A URL that you can access for additional remediation guidance."""

    severity_level: Optional[SeverityLevelOrStr] = Field(default=UNSET, alias="SeverityLevel")
    """The relative risk associated with any violations of this type."""


class AnnotationDict(TypedDict):
    annotation_name: NotRequired[str]
    status: NotRequired[StatusAnnotationOrStr]
    status_message: NotRequired[str]
    remediation_message: NotRequired[str]
    remediation_link: NotRequired[str]
    severity_level: NotRequired[SeverityLevelOrStr]
