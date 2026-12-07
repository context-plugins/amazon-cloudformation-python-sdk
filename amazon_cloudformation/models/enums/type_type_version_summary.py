from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeTypeVersionSummary(str, Enum):
    """The kind of extension."""

    RESOURCE = "RESOURCE"
    MODULE = "MODULE"
    HOOK = "HOOK"

    __str__ = str.__str__


TypeTypeVersionSummaryOrStr: TypeAlias = Annotated[
    TypeTypeVersionSummary | str, open_enum_validator(TypeTypeVersionSummary)
]
