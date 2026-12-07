from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ScanType(str, Enum):
    """The scan type that has been completed."""

    FULL = "FULL"
    PARTIAL = "PARTIAL"

    __str__ = str.__str__


ScanTypeOrStr: TypeAlias = Annotated[ScanType | str, open_enum_validator(ScanType)]
