from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class OperationType(str, Enum):
    """The type of operation."""

    CREATE_STACK = "CREATE_STACK"
    UPDATE_STACK = "UPDATE_STACK"
    DELETE_STACK = "DELETE_STACK"
    CONTINUE_ROLLBACK = "CONTINUE_ROLLBACK"
    ROLLBACK = "ROLLBACK"
    CREATE_CHANGESET = "CREATE_CHANGESET"

    __str__ = str.__str__


OperationTypeOrStr: TypeAlias = Annotated[OperationType | str, open_enum_validator(OperationType)]
