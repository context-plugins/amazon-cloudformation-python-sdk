from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DescribeStackDriftDetectionStatusInput(SdkBaseModel):
    stack_drift_detection_id: str = Field(alias="StackDriftDetectionId")
    """The ID of the drift detection results of this operation. CloudFormation generates new results, with a new drift
    detection ID, each time this operation is run. However, the number of drift results CloudFormation retains for any
    given stack, and for how long, may vary."""


class DescribeStackDriftDetectionStatusInputDict(TypedDict):
    stack_drift_detection_id: str
