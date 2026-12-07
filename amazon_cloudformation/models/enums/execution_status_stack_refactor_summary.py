from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ExecutionStatusStackRefactorSummary(str, Enum):
    """The operation status that's provided after calling the ExecuteStackRefactor action."""

    UNAVAILABLE = "UNAVAILABLE"
    AVAILABLE = "AVAILABLE"
    OBSOLETE = "OBSOLETE"
    EXECUTE_IN_PROGRESS = "EXECUTE_IN_PROGRESS"
    EXECUTE_COMPLETE = "EXECUTE_COMPLETE"
    EXECUTE_FAILED = "EXECUTE_FAILED"
    ROLLBACK_IN_PROGRESS = "ROLLBACK_IN_PROGRESS"
    ROLLBACK_COMPLETE = "ROLLBACK_COMPLETE"
    ROLLBACK_FAILED = "ROLLBACK_FAILED"

    __str__ = str.__str__


ExecutionStatusStackRefactorSummaryOrStr: TypeAlias = Annotated[
    ExecutionStatusStackRefactorSummary | str, open_enum_validator(ExecutionStatusStackRefactorSummary)
]
