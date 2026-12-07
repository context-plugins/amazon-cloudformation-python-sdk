from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DetectionStatus(str, Enum):
    """The status of the stack drift detection operation. DETECTION_COMPLETE: The stack drift detection operation has
    successfully completed for all resources in the stack that support drift detection. (Resources that don't currently
    support stack detection remain unchecked.) If you specified logical resource IDs for CloudFormation to use as a
    filter for the stack drift detection operation, only the resources with those logical IDs are checked for drift.
    DETECTION_FAILED: The stack drift detection operation has failed for at least one resource in the stack. Results
    will be available for resources on"""

    DETECTION_IN_PROGRESS = "DETECTION_IN_PROGRESS"
    DETECTION_FAILED = "DETECTION_FAILED"
    DETECTION_COMPLETE = "DETECTION_COMPLETE"

    __str__ = str.__str__


DetectionStatusOrStr: TypeAlias = Annotated[DetectionStatus | str, open_enum_validator(DetectionStatus)]
