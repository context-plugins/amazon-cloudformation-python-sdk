from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Entity(str, Enum):
    """The type that will be evaluated in the StackRefactorAction. The following are potential Entity types: Stack
    Resource"""

    RESOURCE = "RESOURCE"
    STACK = "STACK"

    __str__ = str.__str__


EntityOrStr: TypeAlias = Annotated[Entity | str, open_enum_validator(Entity)]
