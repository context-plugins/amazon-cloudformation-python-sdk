from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeVariantHqnqrw(str, Enum):
    """The kind of extension. Conditional: You must specify either TypeName and Type, or Arn."""

    RESOURCE = "RESOURCE"
    MODULE = "MODULE"
    HOOK = "HOOK"

    __str__ = str.__str__


TypeVariantHqnqrwOrStr: TypeAlias = Annotated[TypeVariantHqnqrw | str, open_enum_validator(TypeVariantHqnqrw)]
