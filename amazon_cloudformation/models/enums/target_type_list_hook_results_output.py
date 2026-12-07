from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TargetTypeListHookResultsOutput(str, Enum):
    """The target type."""

    CHANGE_SET = "CHANGE_SET"
    STACK = "STACK"
    RESOURCE = "RESOURCE"
    CLOUD_CONTROL = "CLOUD_CONTROL"

    __str__ = str.__str__


TargetTypeListHookResultsOutputOrStr: TypeAlias = Annotated[
    TargetTypeListHookResultsOutput | str, open_enum_validator(TargetTypeListHookResultsOutput)
]
