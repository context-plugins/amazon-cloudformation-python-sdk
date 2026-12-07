from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class RollbackTrigger(SdkBaseModel):
    arn: str = Field(alias="Arn")
    """The Amazon Resource Name (ARN) of the rollback trigger. If a specified trigger is missing, the entire stack
    operation fails and is rolled back."""

    type_: str = Field(alias="Type")
    """The resource type of the rollback trigger. Specify either AWS::CloudWatch::Alarm or
    AWS::CloudWatch::CompositeAlarm resource types."""


class RollbackTriggerDict(TypedDict):
    arn: str
    type_: str
