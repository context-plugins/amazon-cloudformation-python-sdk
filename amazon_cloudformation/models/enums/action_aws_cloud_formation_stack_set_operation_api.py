from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ActionAwsCloudFormationStackSetOperationApi(str, Enum):
    """The type of StackSet operation: CREATE, UPDATE, or DELETE. Create and delete operations affect only the specified
    stack instances that are associated with the specified StackSet. Update operations affect both the StackSet itself,
    in addition to all associated stack instances."""

    CREATE = "CREATE"
    UPDATE = "UPDATE"
    DELETE = "DELETE"
    DETECT_DRIFT = "DETECT_DRIFT"

    __str__ = str.__str__


ActionAwsCloudFormationStackSetOperationApiOrStr: TypeAlias = Annotated[
    ActionAwsCloudFormationStackSetOperationApi | str, open_enum_validator(ActionAwsCloudFormationStackSetOperationApi)
]
