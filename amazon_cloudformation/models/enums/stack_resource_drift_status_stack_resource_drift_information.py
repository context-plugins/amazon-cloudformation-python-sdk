from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StackResourceDriftStatusStackResourceDriftInformation(str, Enum):
    """Status of the resource's actual configuration compared to its expected configuration DELETED: The resource
    differs from its expected configuration in that it has been deleted. MODIFIED: The resource differs from its
    expected configuration. NOT_CHECKED: CloudFormation has not checked if the resource differs from its expected
    configuration. Any resources that do not currently support drift detection have a status of NOT_CHECKED. For more
    information, see Resource type support for imports and drift detection. IN_SYNC: The resource's actual configuration
    matches its expected configuration."""

    IN_SYNC = "IN_SYNC"
    MODIFIED = "MODIFIED"
    DELETED = "DELETED"
    NOT_CHECKED = "NOT_CHECKED"
    UNKNOWN = "UNKNOWN"
    UNSUPPORTED = "UNSUPPORTED"

    __str__ = str.__str__


StackResourceDriftStatusStackResourceDriftInformationOrStr: TypeAlias = Annotated[
    StackResourceDriftStatusStackResourceDriftInformation | str,
    open_enum_validator(StackResourceDriftStatusStackResourceDriftInformation),
]
