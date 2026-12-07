from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionDescribeStackResourcesRequest(SdkBaseModel):
    action: Literal["DescribeStackResources"] = Field(default="DescribeStackResources", alias="Action")
    version: Literal["2010-05-15"] = Field(default="2010-05-15", alias="Version")
    stack_name: Optional[str] = Field(default=UNSET, alias="StackName")
    """The name or the unique stack ID that is associated with the stack, which aren't always interchangeable: Running
    stacks: You can specify either the stack's name or its unique stack ID. Deleted stacks: You must specify the unique
    stack ID. Required: Conditional. If you don't specify StackName, you must specify PhysicalResourceId."""

    logical_resource_id: Optional[str] = Field(default=UNSET, alias="LogicalResourceId")
    """The logical name of the resource as specified in the template."""

    physical_resource_id: Optional[str] = Field(default=UNSET, alias="PhysicalResourceId")
    """The name or unique identifier that corresponds to a physical instance ID of a resource supported by
    CloudFormation. For example, for an Amazon Elastic Compute Cloud (EC2) instance, PhysicalResourceId corresponds to
    the InstanceId. You can pass the EC2 InstanceId to DescribeStackResources to find which stack the instance belongs
    to and what other resources are part of the stack. Required: Conditional. If you don't specify PhysicalResourceId,
    you must specify StackName."""


class ActionDescribeStackResourcesRequestDict(TypedDict):
    action: Literal["DescribeStackResources"]
    version: Literal["2010-05-15"]
    stack_name: NotRequired[str]
    logical_resource_id: NotRequired[str]
    physical_resource_id: NotRequired[str]
