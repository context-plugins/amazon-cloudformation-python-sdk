from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusDescribeChangeSetHooksOutput(str, Enum):
    """Provides the status of the change set Hook."""

    PLANNING = "PLANNING"
    PLANNED = "PLANNED"
    UNAVAILABLE = "UNAVAILABLE"

    __str__ = str.__str__


StatusDescribeChangeSetHooksOutputOrStr: TypeAlias = Annotated[
    StatusDescribeChangeSetHooksOutput | str, open_enum_validator(StatusDescribeChangeSetHooksOutput)
]
