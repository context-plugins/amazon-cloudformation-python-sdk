from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeAwsCloudFormationOperationsApi(str, Enum):
    """The extension type. Conditional: You must specify PublicTypeArn, or TypeName, Type, and PublisherId."""

    RESOURCE = "RESOURCE"
    MODULE = "MODULE"
    HOOK = "HOOK"

    __str__ = str.__str__


TypeAwsCloudFormationOperationsApiOrStr: TypeAlias = Annotated[
    TypeAwsCloudFormationOperationsApi | str, open_enum_validator(TypeAwsCloudFormationOperationsApi)
]
