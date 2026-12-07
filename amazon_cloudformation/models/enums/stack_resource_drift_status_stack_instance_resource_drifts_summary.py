from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StackResourceDriftStatusStackInstanceResourceDriftsSummary(str, Enum):
    """The drift status of the resource in a stack instance. DELETED: The resource differs from its expected template
    configuration in that the resource has been deleted. MODIFIED: One or more resource properties differ from their
    expected template values. IN_SYNC: The resource's actual configuration matches its expected template configuration.
    NOT_CHECKED: CloudFormation doesn't currently return this value."""

    IN_SYNC = "IN_SYNC"
    MODIFIED = "MODIFIED"
    DELETED = "DELETED"
    NOT_CHECKED = "NOT_CHECKED"
    UNKNOWN = "UNKNOWN"
    UNSUPPORTED = "UNSUPPORTED"

    __str__ = str.__str__


StackResourceDriftStatusStackInstanceResourceDriftsSummaryOrStr: TypeAlias = Annotated[
    StackResourceDriftStatusStackInstanceResourceDriftsSummary | str,
    open_enum_validator(StackResourceDriftStatusStackInstanceResourceDriftsSummary),
]
