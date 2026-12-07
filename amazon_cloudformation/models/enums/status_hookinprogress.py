from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusHookinprogress(str, Enum):
    """The status of the Hook invocation. The following statuses are possible: HOOK_IN_PROGRESS: The Hook is currently
    running. HOOK_COMPLETE_SUCCEEDED: The Hook completed successfully. HOOK_COMPLETE_FAILED: The Hook completed but
    failed validation. HOOK_FAILED: The Hook encountered an error during execution."""

    HOOK_IN_PROGRESS = "HOOK_IN_PROGRESS"
    HOOK_COMPLETE_SUCCEEDED = "HOOK_COMPLETE_SUCCEEDED"
    HOOK_COMPLETE_FAILED = "HOOK_COMPLETE_FAILED"
    HOOK_FAILED = "HOOK_FAILED"

    __str__ = str.__str__


StatusHookinprogressOrStr: TypeAlias = Annotated[StatusHookinprogress | str, open_enum_validator(StatusHookinprogress)]
