from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class FailureMode(str, Enum):
    """Specify the Hook failure mode for non-compliant resources in the followings ways. FAIL Stops provisioning
    resources. WARN Allows provisioning to continue with a warning message."""

    FAIL = "FAIL"
    WARN = "WARN"

    __str__ = str.__str__


FailureModeOrStr: TypeAlias = Annotated[FailureMode | str, open_enum_validator(FailureMode)]
