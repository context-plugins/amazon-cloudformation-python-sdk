from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.status_success import StatusSuccessOrStr


class ActionSignalResourceRequest(SdkBaseModel):
    action: Literal["SignalResource"] = Field(default="SignalResource", alias="Action")
    version: Literal["2010-05-15"] = Field(default="2010-05-15", alias="Version")
    stack_name: str = Field(alias="StackName")
    """The stack name or unique stack ID that includes the resource that you want to signal."""

    logical_resource_id: str = Field(alias="LogicalResourceId")
    """The logical ID of the resource that you want to signal. The logical ID is the name of the resource that given in
    the template."""

    unique_id: str = Field(alias="UniqueId")
    """A unique ID of the signal. When you signal Amazon EC2 instances or Auto Scaling groups, specify the instance ID
    that you are signaling as the unique ID. If you send multiple signals to a single resource (such as signaling a wait
    condition), each signal requires a different unique ID."""

    status: StatusSuccessOrStr = Field(alias="Status")
    """The status of the signal, which is either success or failure. A failure signal causes CloudFormation to
    immediately fail the stack creation or update."""


class ActionSignalResourceRequestDict(TypedDict):
    action: Literal["SignalResource"]
    version: Literal["2010-05-15"]
    stack_name: str
    logical_resource_id: str
    unique_id: str
    status: StatusSuccessOrStr
