from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusDescribeChangeSetOutput(str, Enum):
    """The current status of the change set, such as CREATE_PENDING, CREATE_COMPLETE, or FAILED."""

    CREATE_PENDING = "CREATE_PENDING"
    CREATE_IN_PROGRESS = "CREATE_IN_PROGRESS"
    CREATE_COMPLETE = "CREATE_COMPLETE"
    DELETE_PENDING = "DELETE_PENDING"
    DELETE_IN_PROGRESS = "DELETE_IN_PROGRESS"
    DELETE_COMPLETE = "DELETE_COMPLETE"
    DELETE_FAILED = "DELETE_FAILED"
    FAILED = "FAILED"

    __str__ = str.__str__


StatusDescribeChangeSetOutputOrStr: TypeAlias = Annotated[
    StatusDescribeChangeSetOutput | str, open_enum_validator(StatusDescribeChangeSetOutput)
]
