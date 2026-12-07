from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SeverityLevel(str, Enum):
    """The relative risk associated with any violations of this type."""

    INFORMATIONAL = "INFORMATIONAL"
    LOW = "LOW"
    MEDIUM = "MEDIUM"
    HIGH = "HIGH"
    CRITICAL = "CRITICAL"

    __str__ = str.__str__


SeverityLevelOrStr: TypeAlias = Annotated[SeverityLevel | str, open_enum_validator(SeverityLevel)]
