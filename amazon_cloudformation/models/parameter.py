from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Parameter(SdkBaseModel):
    parameter_key: Optional[str] = Field(default=UNSET, alias="ParameterKey")
    """The key associated with the parameter. If you don't specify a key and value for a particular parameter,
    CloudFormation uses the default value that's specified in your template."""

    parameter_value: Optional[str] = Field(default=UNSET, alias="ParameterValue")
    """The input value associated with the parameter."""

    use_previous_value: Optional[bool] = Field(default=UNSET, alias="UsePreviousValue")
    """During a stack update, use the existing parameter value that the stack is using for a given parameter key. If you
    specify true, do not specify a parameter value."""

    resolved_value: Optional[str] = Field(default=UNSET, alias="ResolvedValue")
    """Read-only. The value that corresponds to a Systems Manager parameter key. This field is returned only for Systems
    Manager parameter types in the template. For more information, see Specify existing resources at runtime with
    CloudFormation-supplied parameter types in the CloudFormation User Guide."""


class ParameterDict(TypedDict):
    parameter_key: NotRequired[str]
    parameter_value: NotRequired[str]
    use_previous_value: NotRequired[bool]
    resolved_value: NotRequired[str]
