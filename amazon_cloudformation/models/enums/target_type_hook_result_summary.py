from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TargetTypeHookResultSummary(str, Enum):
    """The target type that the Hook was invoked against."""

    CHANGE_SET = "CHANGE_SET"
    STACK = "STACK"
    RESOURCE = "RESOURCE"
    CLOUD_CONTROL = "CLOUD_CONTROL"

    __str__ = str.__str__


TargetTypeHookResultSummaryOrStr: TypeAlias = Annotated[
    TargetTypeHookResultSummary | str, open_enum_validator(TargetTypeHookResultSummary)
]
