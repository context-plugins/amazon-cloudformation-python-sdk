from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class HookStatus(str, Enum):
    """The status of the Hook invocation."""

    HOOK_IN_PROGRESS = "HOOK_IN_PROGRESS"
    HOOK_COMPLETE_SUCCEEDED = "HOOK_COMPLETE_SUCCEEDED"
    HOOK_COMPLETE_FAILED = "HOOK_COMPLETE_FAILED"
    HOOK_FAILED = "HOOK_FAILED"

    __str__ = str.__str__


HookStatusOrStr: TypeAlias = Annotated[HookStatus | str, open_enum_validator(HookStatus)]
