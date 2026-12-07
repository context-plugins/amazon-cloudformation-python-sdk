from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ProgressStatus(str, Enum):
    """The current status of the extension registration request."""

    COMPLETE = "COMPLETE"
    IN_PROGRESS = "IN_PROGRESS"
    FAILED = "FAILED"

    __str__ = str.__str__


ProgressStatusOrStr: TypeAlias = Annotated[ProgressStatus | str, open_enum_validator(ProgressStatus)]
