from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DriftStatusStackSetSummary(str, Enum):
    """Status of the StackSet's actual configuration compared to its expected template and parameter configuration.
    DRIFTED: One or more of the stack instances belonging to the StackSet differs from the expected template and
    parameter configuration. A stack instance is considered to have drifted if one or more of the resources in the
    associated stack have drifted. NOT_CHECKED: CloudFormation hasn't checked the StackSet for drift. IN_SYNC: All the
    stack instances belonging to the StackSet match the expected template and parameter configuration. UNKNOWN: This
    value is reserved for future use."""

    DRIFTED = "DRIFTED"
    IN_SYNC = "IN_SYNC"
    UNKNOWN = "UNKNOWN"
    NOT_CHECKED = "NOT_CHECKED"

    __str__ = str.__str__


DriftStatusStackSetSummaryOrStr: TypeAlias = Annotated[
    DriftStatusStackSetSummary | str, open_enum_validator(DriftStatusStackSetSummary)
]
