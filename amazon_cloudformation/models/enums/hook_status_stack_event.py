from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class HookStatusStackEvent(str, Enum):
    """Provides the status of the change set Hook."""

    HOOK_IN_PROGRESS = "HOOK_IN_PROGRESS"
    HOOK_COMPLETE_SUCCEEDED = "HOOK_COMPLETE_SUCCEEDED"
    HOOK_COMPLETE_FAILED = "HOOK_COMPLETE_FAILED"
    HOOK_FAILED = "HOOK_FAILED"

    __str__ = str.__str__


HookStatusStackEventOrStr: TypeAlias = Annotated[HookStatusStackEvent | str, open_enum_validator(HookStatusStackEvent)]
