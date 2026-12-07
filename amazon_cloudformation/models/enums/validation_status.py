from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ValidationStatus(str, Enum):
    """The status of the validation."""

    FAILED = "FAILED"
    SKIPPED = "SKIPPED"

    __str__ = str.__str__


ValidationStatusOrStr: TypeAlias = Annotated[ValidationStatus | str, open_enum_validator(ValidationStatus)]
