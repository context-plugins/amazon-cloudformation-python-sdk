from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ActionDescribeStackDriftDetectionStatusRequest(SdkBaseModel):
    action: Literal["DescribeStackDriftDetectionStatus"] = Field(
        default="DescribeStackDriftDetectionStatus", alias="Action"
    )
    version: Literal["2010-05-15"] = Field(default="2010-05-15", alias="Version")
    stack_drift_detection_id: str = Field(alias="StackDriftDetectionId")
    """The ID of the drift detection results of this operation. CloudFormation generates new results, with a new drift
    detection ID, each time this operation is run. However, the number of drift results CloudFormation retains for any
    given stack, and for how long, may vary."""


class ActionDescribeStackDriftDetectionStatusRequestDict(TypedDict):
    action: Literal["DescribeStackDriftDetectionStatus"]
    version: Literal["2010-05-15"]
    stack_drift_detection_id: str
