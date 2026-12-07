from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .rollback_trigger import RollbackTrigger, RollbackTriggerDict


class RollbackConfiguration(SdkBaseModel):
    rollback_triggers: Optional[list[RollbackTrigger]] = Field(default=UNSET, alias="RollbackTriggers")
    """The triggers to monitor during stack creation or update actions. By default, CloudFormation saves the rollback
    triggers specified for a stack and applies them to any subsequent update operations for the stack, unless you
    specify otherwise. If you do specify rollback triggers for this parameter, those triggers replace any list of
    triggers previously specified for the stack. This means: To use the rollback triggers previously specified for this
    stack, if any, don't specify this parameter. To specify new or updated rollback triggers, you must specify all the
    triggers that you want used for this s"""

    monitoring_time_in_minutes: Optional[int] = Field(default=UNSET, alias="MonitoringTimeInMinutes")
    """The amount of time, in minutes, during which CloudFormation should monitor all the rollback triggers after the
    stack creation or update operation deploys all necessary resources. The default is 0 minutes. If you specify a
    monitoring period but don't specify any rollback triggers, CloudFormation still waits the specified period of time
    before cleaning up old resources after update operations. You can use this monitoring period to perform any manual
    stack validation desired, and manually cancel the stack creation or update (using CancelUpdateStack, for example) as
    necessary. If you specify 0 for"""


class RollbackConfigurationDict(TypedDict):
    rollback_triggers: NotRequired[list[RollbackTriggerDict]]
    monitoring_time_in_minutes: NotRequired[int]
