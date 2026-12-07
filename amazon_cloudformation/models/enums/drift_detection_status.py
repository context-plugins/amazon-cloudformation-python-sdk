from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DriftDetectionStatus(str, Enum):
    """The status of the StackSet drift detection operation. COMPLETED: The drift detection operation completed without
    failing on any stack instances. FAILED: The drift detection operation exceeded the specified failure tolerance.
    PARTIAL_SUCCESS: The drift detection operation completed without exceeding the failure tolerance for the operation.
    IN_PROGRESS: The drift detection operation is currently being performed. STOPPED: The user has canceled the drift
    detection operation."""

    COMPLETED = "COMPLETED"
    FAILED = "FAILED"
    PARTIAL_SUCCESS = "PARTIAL_SUCCESS"
    IN_PROGRESS = "IN_PROGRESS"
    STOPPED = "STOPPED"

    __str__ = str.__str__


DriftDetectionStatusOrStr: TypeAlias = Annotated[DriftDetectionStatus | str, open_enum_validator(DriftDetectionStatus)]
