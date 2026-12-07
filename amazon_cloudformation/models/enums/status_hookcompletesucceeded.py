from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusHookcompletesucceeded(str, Enum):
    """Filters results by the status of Hook invocations. Can only be used in combination with TypeArn. Valid values
    are: HOOK_IN_PROGRESS: The Hook is currently running. HOOK_COMPLETE_SUCCEEDED: The Hook completed successfully.
    HOOK_COMPLETE_FAILED: The Hook completed but failed validation. HOOK_FAILED: The Hook encountered an error during
    execution."""

    HOOK_IN_PROGRESS = "HOOK_IN_PROGRESS"
    HOOK_COMPLETE_SUCCEEDED = "HOOK_COMPLETE_SUCCEEDED"
    HOOK_COMPLETE_FAILED = "HOOK_COMPLETE_FAILED"
    HOOK_FAILED = "HOOK_FAILED"

    __str__ = str.__str__


StatusHookcompletesucceededOrStr: TypeAlias = Annotated[
    StatusHookcompletesucceeded | str, open_enum_validator(StatusHookcompletesucceeded)
]
