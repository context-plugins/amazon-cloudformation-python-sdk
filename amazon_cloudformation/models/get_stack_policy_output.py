from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetStackPolicyOutput(SdkBaseModel):
    stack_policy_body: Optional[str] = Field(default=UNSET, alias="StackPolicyBody")
    """Structure that contains the stack policy body. For more information, see Prevent updates to stack resources in
    the CloudFormation User Guide."""


class GetStackPolicyOutputDict(TypedDict):
    stack_policy_body: NotRequired[str]
