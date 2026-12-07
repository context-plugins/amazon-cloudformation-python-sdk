from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StackResourceDriftStatusFilter(str, Enum):
    IN_SYNC = "IN_SYNC"
    MODIFIED = "MODIFIED"
    DELETED = "DELETED"
    NOT_CHECKED = "NOT_CHECKED"
    UNKNOWN = "UNKNOWN"
    UNSUPPORTED = "UNSUPPORTED"

    __str__ = str.__str__


StackResourceDriftStatusFilterOrStr: TypeAlias = Annotated[
    StackResourceDriftStatusFilter | str, open_enum_validator(StackResourceDriftStatusFilter)
]
