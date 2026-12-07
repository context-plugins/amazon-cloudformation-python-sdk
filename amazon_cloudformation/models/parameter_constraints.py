from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ParameterConstraints(SdkBaseModel):
    allowed_values: Optional[list[str]] = Field(default=UNSET, alias="AllowedValues")
    """A list of values that are permitted for a parameter."""


class ParameterConstraintsDict(TypedDict):
    allowed_values: NotRequired[list[str]]
