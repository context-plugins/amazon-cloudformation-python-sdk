from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeTypeConfigurationIdentifier(str, Enum):
    """The type of extension."""

    RESOURCE = "RESOURCE"
    MODULE = "MODULE"
    HOOK = "HOOK"

    __str__ = str.__str__


TypeTypeConfigurationIdentifierOrStr: TypeAlias = Annotated[
    TypeTypeConfigurationIdentifier | str, open_enum_validator(TypeTypeConfigurationIdentifier)
]
