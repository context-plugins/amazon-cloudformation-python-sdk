from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class TemplateSummaryConfig(SdkBaseModel):
    treat_unrecognized_resource_types_as_warnings: Optional[bool] = Field(
        default=UNSET, alias="TreatUnrecognizedResourceTypesAsWarnings"
    )
    """If set to True, any unrecognized resource types generate warnings and not an error. Any unrecognized resource
    types are returned in the Warnings output parameter."""


class TemplateSummaryConfigDict(TypedDict):
    treat_unrecognized_resource_types_as_warnings: NotRequired[bool]
