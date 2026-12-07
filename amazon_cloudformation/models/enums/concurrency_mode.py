from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ConcurrencyMode(str, Enum):
    """Specifies how the concurrency level behaves during the operation execution. STRICT_FAILURE_TOLERANCE: This option
    dynamically lowers the concurrency level to ensure the number of failed accounts never exceeds the value of
    FailureToleranceCount +1. The initial actual concurrency is set to the lower of either the value of the
    MaxConcurrentCount, or the value of FailureToleranceCount +1. The actual concurrency is then reduced proportionally
    by the number of failures. This is the default behavior. If failure tolerance or Maximum concurrent accounts are set
    to percentages, the behavior is similar."""

    STRICT_FAILURE_TOLERANCE = "STRICT_FAILURE_TOLERANCE"
    SOFT_FAILURE_TOLERANCE = "SOFT_FAILURE_TOLERANCE"

    __str__ = str.__str__


ConcurrencyModeOrStr: TypeAlias = Annotated[ConcurrencyMode | str, open_enum_validator(ConcurrencyMode)]
