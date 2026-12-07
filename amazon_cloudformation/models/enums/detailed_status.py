from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DetailedStatus(str, Enum):
    """Additional status information about the operation."""

    CONFIGURATION_COMPLETE = "CONFIGURATION_COMPLETE"
    VALIDATION_FAILED = "VALIDATION_FAILED"

    __str__ = str.__str__


DetailedStatusOrStr: TypeAlias = Annotated[DetailedStatus | str, open_enum_validator(DetailedStatus)]
