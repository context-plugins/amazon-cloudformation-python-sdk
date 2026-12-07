from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StackResourceDriftStatusStackResourceDriftInformationSummary(str, Enum):
    """Status of the resource's actual configuration compared to its expected configuration. DELETED: The resource
    differs from its expected configuration in that it has been deleted. MODIFIED: The resource differs from its
    expected configuration. NOT_CHECKED: CloudFormation hasn't checked if the resource differs from its expected
    configuration. Any resources that don't currently support drift detection have a status of NOT_CHECKED. For more
    information, see Resource type support for imports and drift detection. If you performed a ContinueUpdateRollback
    operation on a stack, resources skipped using R"""

    IN_SYNC = "IN_SYNC"
    MODIFIED = "MODIFIED"
    DELETED = "DELETED"
    NOT_CHECKED = "NOT_CHECKED"
    UNKNOWN = "UNKNOWN"
    UNSUPPORTED = "UNSUPPORTED"

    __str__ = str.__str__


StackResourceDriftStatusStackResourceDriftInformationSummaryOrStr: TypeAlias = Annotated[
    StackResourceDriftStatusStackResourceDriftInformationSummary | str,
    open_enum_validator(StackResourceDriftStatusStackResourceDriftInformationSummary),
]
