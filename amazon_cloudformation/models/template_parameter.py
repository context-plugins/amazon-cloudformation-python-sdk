from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class TemplateParameter(SdkBaseModel):
    parameter_key: Optional[str] = Field(default=UNSET, alias="ParameterKey")
    """The name associated with the parameter."""

    default_value: Optional[str] = Field(default=UNSET, alias="DefaultValue")
    """The default value associated with the parameter."""

    no_echo: Optional[bool] = Field(default=UNSET, alias="NoEcho")
    """Flag indicating whether the parameter should be displayed as plain text in logs and UIs."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """User defined description associated with the parameter."""


class TemplateParameterDict(TypedDict):
    parameter_key: NotRequired[str]
    default_value: NotRequired[str]
    no_echo: NotRequired[bool]
    description: NotRequired[str]
