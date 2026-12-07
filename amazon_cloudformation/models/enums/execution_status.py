from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ExecutionStatus(str, Enum):
    """If the change set execution status is AVAILABLE, you can execute the change set. If you can't execute the change
    set, the status indicates why. For example, a change set might be in an UNAVAILABLE state because CloudFormation is
    still creating it or in an OBSOLETE state because the stack was already updated."""

    UNAVAILABLE = "UNAVAILABLE"
    AVAILABLE = "AVAILABLE"
    EXECUTE_IN_PROGRESS = "EXECUTE_IN_PROGRESS"
    EXECUTE_COMPLETE = "EXECUTE_COMPLETE"
    EXECUTE_FAILED = "EXECUTE_FAILED"
    OBSOLETE = "OBSOLETE"

    __str__ = str.__str__


ExecutionStatusOrStr: TypeAlias = Annotated[ExecutionStatus | str, open_enum_validator(ExecutionStatus)]
