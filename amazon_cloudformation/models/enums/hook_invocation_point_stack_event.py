from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class HookInvocationPointStackEvent(str, Enum):
    """The specific point in the provisioning process where the Hook is invoked."""

    PRE_PROVISION = "PRE_PROVISION"

    __str__ = str.__str__


HookInvocationPointStackEventOrStr: TypeAlias = Annotated[
    HookInvocationPointStackEvent | str, open_enum_validator(HookInvocationPointStackEvent)
]
