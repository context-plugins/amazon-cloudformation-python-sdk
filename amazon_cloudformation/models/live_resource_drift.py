from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class LiveResourceDrift(SdkBaseModel):
    previous_value: Optional[str] = Field(default=UNSET, alias="PreviousValue")
    """The configuration value from the previous CloudFormation deployment."""

    actual_value: Optional[str] = Field(default=UNSET, alias="ActualValue")
    """The current live configuration value of the resource property."""

    drift_detection_timestamp: Optional[RFC3339DateTime] = Field(default=UNSET, alias="DriftDetectionTimestamp")
    """The timestamp when drift was detected for this resource property."""


class LiveResourceDriftDict(TypedDict):
    previous_value: NotRequired[str]
    actual_value: NotRequired[str]
    drift_detection_timestamp: NotRequired[RFC3339DateTime]
