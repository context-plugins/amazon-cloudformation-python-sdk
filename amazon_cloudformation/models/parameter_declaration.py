from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .parameter_constraints import ParameterConstraints, ParameterConstraintsDict


class ParameterDeclaration(SdkBaseModel):
    parameter_key: Optional[str] = Field(default=UNSET, alias="ParameterKey")
    """The name that's associated with the parameter."""

    default_value: Optional[str] = Field(default=UNSET, alias="DefaultValue")
    """The default value of the parameter."""

    parameter_type: Optional[str] = Field(default=UNSET, alias="ParameterType")
    """The type of parameter."""

    no_echo: Optional[bool] = Field(default=UNSET, alias="NoEcho")
    """Flag that indicates whether the parameter value is shown as plain text in logs and in the Amazon Web Services
    Management Console."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description that's associate with the parameter."""

    parameter_constraints: Optional[ParameterConstraints] = Field(default=UNSET, alias="ParameterConstraints")


class ParameterDeclarationDict(TypedDict):
    parameter_key: NotRequired[str]
    default_value: NotRequired[str]
    parameter_type: NotRequired[str]
    no_echo: NotRequired[bool]
    description: NotRequired[str]
    parameter_constraints: NotRequired[ParameterConstraintsDict]
