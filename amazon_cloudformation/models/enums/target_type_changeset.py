from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TargetTypeChangeset(str, Enum):
    """Filters results by target type. Currently, only CHANGE_SET and CLOUD_CONTROL are supported filter options.
    Required when TargetId is specified and cannot be used otherwise."""

    CHANGE_SET = "CHANGE_SET"
    STACK = "STACK"
    RESOURCE = "RESOURCE"
    CLOUD_CONTROL = "CLOUD_CONTROL"

    __str__ = str.__str__


TargetTypeChangesetOrStr: TypeAlias = Annotated[TargetTypeChangeset | str, open_enum_validator(TargetTypeChangeset)]
