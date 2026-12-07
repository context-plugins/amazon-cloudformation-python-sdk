from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionSetStackPolicyRequest(SdkBaseModel):
    action: Literal["SetStackPolicy"] = Field(default="SetStackPolicy", alias="Action")
    version: Literal["2010-05-15"] = Field(default="2010-05-15", alias="Version")
    stack_name: str = Field(alias="StackName")
    """The name or unique stack ID that you want to associate a policy with."""

    stack_policy_body: Optional[str] = Field(default=UNSET, alias="StackPolicyBody")
    """Structure that contains the stack policy body. For more information, see Prevent updates to stack resources in
    the CloudFormation User Guide. You can specify either the StackPolicyBody or the StackPolicyURL parameter, but not
    both."""

    stack_policy_url: Optional[str] = Field(default=UNSET, alias="StackPolicyURL")
    """Location of a file that contains the stack policy. The URL must point to a policy (maximum size: 16 KB) located
    in an Amazon S3 bucket in the same Amazon Web Services Region as the stack. The location for an Amazon S3 bucket
    must start with https://. URLs from S3 static websites are not supported. You can specify either the StackPolicyBody
    or the StackPolicyURL parameter, but not both."""


class ActionSetStackPolicyRequestDict(TypedDict):
    action: Literal["SetStackPolicy"]
    version: Literal["2010-05-15"]
    stack_name: str
    stack_policy_body: NotRequired[str]
    stack_policy_url: NotRequired[str]
