from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ScanTypeFilter(str, Enum):
    """The scan type that you want to get summary information about. The default is FULL."""

    FULL = "FULL"
    PARTIAL = "PARTIAL"

    __str__ = str.__str__


ScanTypeFilterOrStr: TypeAlias = Annotated[ScanTypeFilter | str, open_enum_validator(ScanTypeFilter)]
