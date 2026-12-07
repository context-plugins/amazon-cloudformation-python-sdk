from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RegistrationStatusFilter(str, Enum):
    """The current status of the extension registration request. The default is IN_PROGRESS."""

    COMPLETE = "COMPLETE"
    IN_PROGRESS = "IN_PROGRESS"
    FAILED = "FAILED"

    __str__ = str.__str__


RegistrationStatusFilterOrStr: TypeAlias = Annotated[
    RegistrationStatusFilter | str, open_enum_validator(RegistrationStatusFilter)
]
