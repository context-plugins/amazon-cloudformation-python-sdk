from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DriftStatusStackInstanceSummary(str, Enum):
    """Status of the stack instance's actual configuration compared to the expected template and parameter configuration
    of the StackSet it belongs to. DRIFTED: The stack differs from the expected template and parameter configuration of
    the StackSet it belongs to. A stack instance is considered to have drifted if one or more of the resources in the
    associated stack have drifted. NOT_CHECKED: CloudFormation hasn't checked if the stack instance differs from its
    expected StackSet configuration. IN_SYNC: The stack instance's actual configuration matches its expected StackSet
    configuration. UNKNOWN: This"""

    DRIFTED = "DRIFTED"
    IN_SYNC = "IN_SYNC"
    UNKNOWN = "UNKNOWN"
    NOT_CHECKED = "NOT_CHECKED"

    __str__ = str.__str__


DriftStatusStackInstanceSummaryOrStr: TypeAlias = Annotated[
    DriftStatusStackInstanceSummary | str, open_enum_validator(DriftStatusStackInstanceSummary)
]
