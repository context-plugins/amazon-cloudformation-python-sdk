from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ValidationFailureMode(str, Enum):
    """Specifies how validation failures are handled."""

    FAIL = "FAIL"
    WARN = "WARN"

    __str__ = str.__str__


ValidationFailureModeOrStr: TypeAlias = Annotated[
    ValidationFailureMode | str, open_enum_validator(ValidationFailureMode)
]
