from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeVariantCcdvnp(str, Enum):
    """The type of extension. Conditional: You must specify ConfigurationArn, or Type and TypeName."""

    RESOURCE = "RESOURCE"
    MODULE = "MODULE"
    HOOK = "HOOK"

    __str__ = str.__str__


TypeVariantCcdvnpOrStr: TypeAlias = Annotated[TypeVariantCcdvnp | str, open_enum_validator(TypeVariantCcdvnp)]
