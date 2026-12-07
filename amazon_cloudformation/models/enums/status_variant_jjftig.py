from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusVariantJjftig(str, Enum):
    """The status of the StackSets that you want to get summary information about."""

    ACTIVE = "ACTIVE"
    DELETED = "DELETED"

    __str__ = str.__str__


StatusVariantJjftigOrStr: TypeAlias = Annotated[StatusVariantJjftig | str, open_enum_validator(StatusVariantJjftig)]
