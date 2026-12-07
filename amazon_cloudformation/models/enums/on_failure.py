from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class OnFailure(str, Enum):
    """Determines what action will be taken if stack creation fails. This must be one of: DO_NOTHING, ROLLBACK, or
    DELETE. You can specify either OnFailure or DisableRollback, but not both. Although the default setting is ROLLBACK,
    there is one exception. This exception occurs when a StackSet attempts to deploy a stack instance and the stack
    instance fails to create successfully. In this case, the CreateStack call overrides the default setting and sets the
    value of OnFailure to DELETE. Default: ROLLBACK"""

    DO_NOTHING = "DO_NOTHING"
    ROLLBACK = "ROLLBACK"
    DELETE = "DELETE"

    __str__ = str.__str__


OnFailureOrStr: TypeAlias = Annotated[OnFailure | str, open_enum_validator(OnFailure)]
