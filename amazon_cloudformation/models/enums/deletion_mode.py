from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DeletionMode(str, Enum):
    """Specifies the deletion mode for the stack. Possible values are: STANDARD - Use the standard behavior. Specifying
    this value is the same as not specifying this parameter. FORCE_DELETE_STACK - Delete the stack if it's stuck in a
    DELETE_FAILED state due to resource deletion failure."""

    STANDARD = "STANDARD"
    FORCE_DELETE_STACK = "FORCE_DELETE_STACK"

    __str__ = str.__str__


DeletionModeOrStr: TypeAlias = Annotated[DeletionMode | str, open_enum_validator(DeletionMode)]
