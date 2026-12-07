from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeVariantZxrhxo(str, Enum):
    """The kind of extension."""

    RESOURCE = "RESOURCE"
    MODULE = "MODULE"
    HOOK = "HOOK"

    __str__ = str.__str__


TypeVariantZxrhxoOrStr: TypeAlias = Annotated[TypeVariantZxrhxo | str, open_enum_validator(TypeVariantZxrhxo)]
