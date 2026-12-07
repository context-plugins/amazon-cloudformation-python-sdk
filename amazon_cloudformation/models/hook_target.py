from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.action_aws_cloud_formation_operations_api import ActionAwsCloudFormationOperationsApiOrStr


class HookTarget(SdkBaseModel):
    target_type: Literal["RESOURCE"] = Field(default="RESOURCE", alias="TargetType")
    """The target type."""

    target_type_name: str = Field(alias="TargetTypeName")
    """The target name, for example, AWS::S3::Bucket."""

    target_id: str = Field(alias="TargetId")
    """The unique identifier of the Hook invocation target."""

    action: ActionAwsCloudFormationOperationsApiOrStr = Field(alias="Action")
    """The action that invoked the Hook."""


class HookTargetDict(TypedDict):
    target_type: Literal["RESOURCE"]
    target_type_name: str
    target_id: str
    action: ActionAwsCloudFormationOperationsApiOrStr
