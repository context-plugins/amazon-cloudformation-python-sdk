from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeVariantNpjami(str, Enum):
    """The kind of the extension. Conditional: You must specify either TypeName and Type, or Arn."""

    RESOURCE = "RESOURCE"
    MODULE = "MODULE"
    HOOK = "HOOK"

    __str__ = str.__str__


TypeVariantNpjamiOrStr: TypeAlias = Annotated[TypeVariantNpjami | str, open_enum_validator(TypeVariantNpjami)]
