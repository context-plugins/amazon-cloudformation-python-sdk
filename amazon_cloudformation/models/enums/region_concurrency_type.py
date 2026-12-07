from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RegionConcurrencyType(str, Enum):
    """The concurrency type of deploying StackSets operations in Regions, could be in parallel or one Region at a
    time."""

    SEQUENTIAL = "SEQUENTIAL"
    PARALLEL = "PARALLEL"

    __str__ = str.__str__


RegionConcurrencyTypeOrStr: TypeAlias = Annotated[
    RegionConcurrencyType | str, open_enum_validator(RegionConcurrencyType)
]
