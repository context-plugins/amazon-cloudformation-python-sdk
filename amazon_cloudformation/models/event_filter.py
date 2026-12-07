from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class EventFilter(SdkBaseModel):
    failed_events: Optional[bool] = Field(default=UNSET, alias="FailedEvents")
    """When set to true, only returns failed events within the operation. This helps quickly identify root causes for a
    failed operation."""


class EventFilterDict(TypedDict):
    failed_events: NotRequired[bool]
