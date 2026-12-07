from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Warnings(SdkBaseModel):
    unrecognized_resource_types: Optional[list[str]] = Field(default=UNSET, alias="UnrecognizedResourceTypes")
    """A list of all of the unrecognized resource types. This is only returned if the TemplateSummaryConfig parameter
    has the TreatUnrecognizedResourceTypesAsWarning configuration set to True."""


class WarningsDict(TypedDict):
    unrecognized_resource_types: NotRequired[list[str]]
