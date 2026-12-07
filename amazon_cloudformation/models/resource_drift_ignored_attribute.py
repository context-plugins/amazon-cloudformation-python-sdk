from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.reason import ReasonOrStr


class ResourceDriftIgnoredAttribute(SdkBaseModel):
    path: Optional[str] = Field(default=UNSET, alias="Path")
    """Path of the resource attribute for which drift was ignored."""

    reason: Optional[ReasonOrStr] = Field(default=UNSET, alias="Reason")
    """Reason why drift was ignored for the attribute, can have 3 possible values: WRITE_ONLY_PROPERTY – Property is not
    included in read response for the resource’s live state. MANAGED_BY_AWS – Property is managed by an Amazon Web
    Services service and is expected to be dynamically modified. SENSITIVE_PROPERTY – Property has a sensitive value,
    such as an Amazon Web Services Secrets Manager value."""


class ResourceDriftIgnoredAttributeDict(TypedDict):
    path: NotRequired[str]
    reason: NotRequired[ReasonOrStr]
