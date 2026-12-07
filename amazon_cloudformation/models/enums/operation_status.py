from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class OperationStatus(str, Enum):
    """The current status of the operation."""

    IN_PROGRESS = "IN_PROGRESS"
    SUCCEEDED = "SUCCEEDED"
    FAILED = "FAILED"

    __str__ = str.__str__


OperationStatusOrStr: TypeAlias = Annotated[OperationStatus | str, open_enum_validator(OperationStatus)]
