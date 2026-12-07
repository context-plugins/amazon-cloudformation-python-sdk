from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ActionStackSetOperationSummary(str, Enum):
    """The type of operation: CREATE, UPDATE, or DELETE. Create and delete operations affect only the specified stack
    instances that are associated with the specified StackSet. Update operations affect both the StackSet itself and all
    associated StackSet instances."""

    CREATE = "CREATE"
    UPDATE = "UPDATE"
    DELETE = "DELETE"
    DETECT_DRIFT = "DETECT_DRIFT"

    __str__ = str.__str__


ActionStackSetOperationSummaryOrStr: TypeAlias = Annotated[
    ActionStackSetOperationSummary | str, open_enum_validator(ActionStackSetOperationSummary)
]
