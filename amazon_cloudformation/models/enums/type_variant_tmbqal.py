from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeVariantTmbqal(str, Enum):
    """The type of the extension. Conditional: You must specify Arn, or TypeName and Type."""

    RESOURCE = "RESOURCE"
    MODULE = "MODULE"
    HOOK = "HOOK"

    __str__ = str.__str__


TypeVariantTmbqalOrStr: TypeAlias = Annotated[TypeVariantTmbqal | str, open_enum_validator(TypeVariantTmbqal)]
