from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class HookFailureMode(str, Enum):
    """Specifies how Hook failures are handled."""

    FAIL = "FAIL"
    WARN = "WARN"

    __str__ = str.__str__


HookFailureModeOrStr: TypeAlias = Annotated[HookFailureMode | str, open_enum_validator(HookFailureMode)]
