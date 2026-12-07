from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .stack_resource_drift import StackResourceDrift, StackResourceDriftDict


class DetectStackResourceDriftOutput(SdkBaseModel):
    stack_resource_drift: StackResourceDrift = Field(alias="StackResourceDrift")


class DetectStackResourceDriftOutputDict(TypedDict):
    stack_resource_drift: StackResourceDriftDict
