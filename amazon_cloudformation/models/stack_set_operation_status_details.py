from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class StackSetOperationStatusDetails(SdkBaseModel):
    failed_stack_instances_count: Optional[int] = Field(default=UNSET, alias="FailedStackInstancesCount")
    """The number of stack instances for which the StackSet operation failed."""


class StackSetOperationStatusDetailsDict(TypedDict):
    failed_stack_instances_count: NotRequired[int]
