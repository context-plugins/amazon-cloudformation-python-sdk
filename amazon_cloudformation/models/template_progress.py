from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class TemplateProgress(SdkBaseModel):
    resources_succeeded: Optional[int] = Field(default=UNSET, alias="ResourcesSucceeded")
    """The number of resources that succeeded the template generation."""

    resources_failed: Optional[int] = Field(default=UNSET, alias="ResourcesFailed")
    """The number of resources that failed the template generation."""

    resources_processing: Optional[int] = Field(default=UNSET, alias="ResourcesProcessing")
    """The number of resources that are in-process for the template generation."""

    resources_pending: Optional[int] = Field(default=UNSET, alias="ResourcesPending")
    """The number of resources that are still pending the template generation."""


class TemplateProgressDict(TypedDict):
    resources_succeeded: NotRequired[int]
    resources_failed: NotRequired[int]
    resources_processing: NotRequired[int]
    resources_pending: NotRequired[int]
