from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeVariantSjqdns(str, Enum):
    """The type of the extension to test. Conditional: You must specify Arn, or TypeName and Type."""

    RESOURCE = "RESOURCE"
    MODULE = "MODULE"
    HOOK = "HOOK"

    __str__ = str.__str__


TypeVariantSjqdnsOrStr: TypeAlias = Annotated[TypeVariantSjqdns | str, open_enum_validator(TypeVariantSjqdns)]
