from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeVariantFvirgl(str, Enum):
    """The type of extension."""

    RESOURCE = "RESOURCE"
    MODULE = "MODULE"
    HOOK = "HOOK"

    __str__ = str.__str__


TypeVariantFvirglOrStr: TypeAlias = Annotated[TypeVariantFvirgl | str, open_enum_validator(TypeVariantFvirgl)]
