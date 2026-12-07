from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class HookInvocationPoint(str, Enum):
    """The point in the operation lifecycle when the Hook was invoked."""

    PRE_PROVISION = "PRE_PROVISION"

    __str__ = str.__str__


HookInvocationPointOrStr: TypeAlias = Annotated[HookInvocationPoint | str, open_enum_validator(HookInvocationPoint)]
