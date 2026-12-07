from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeVariantMvapjp(str, Enum):
    """The extension type. Conditional: You must specify either Arn, or TypeName and Type."""

    RESOURCE = "RESOURCE"
    MODULE = "MODULE"
    HOOK = "HOOK"

    __str__ = str.__str__


TypeVariantMvapjpOrStr: TypeAlias = Annotated[TypeVariantMvapjp | str, open_enum_validator(TypeVariantMvapjp)]
