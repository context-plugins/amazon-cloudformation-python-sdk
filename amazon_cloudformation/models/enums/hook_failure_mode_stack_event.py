from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class HookFailureModeStackEvent(str, Enum):
    """Specify the Hook failure mode for non-compliant resources in the followings ways. FAIL Stops provisioning
    resources. WARN Allows provisioning to continue with a warning message."""

    FAIL = "FAIL"
    WARN = "WARN"

    __str__ = str.__str__


HookFailureModeStackEventOrStr: TypeAlias = Annotated[
    HookFailureModeStackEvent | str, open_enum_validator(HookFailureModeStackEvent)
]
