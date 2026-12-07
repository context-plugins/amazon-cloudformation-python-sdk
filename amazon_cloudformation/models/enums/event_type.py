from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class EventType(str, Enum):
    """The type of event."""

    STACK_EVENT = "STACK_EVENT"
    PROGRESS_EVENT = "PROGRESS_EVENT"
    VALIDATION_ERROR = "VALIDATION_ERROR"
    PROVISIONING_ERROR = "PROVISIONING_ERROR"
    HOOK_INVOCATION_ERROR = "HOOK_INVOCATION_ERROR"

    __str__ = str.__str__


EventTypeOrStr: TypeAlias = Annotated[EventType | str, open_enum_validator(EventType)]
