from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class FailureModeVariantWqtarb(str, Enum):
    """The failure mode of the invocation."""

    FAIL = "FAIL"
    WARN = "WARN"

    __str__ = str.__str__


FailureModeVariantWqtarbOrStr: TypeAlias = Annotated[
    FailureModeVariantWqtarb | str, open_enum_validator(FailureModeVariantWqtarb)
]
