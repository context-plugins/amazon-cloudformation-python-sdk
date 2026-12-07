from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ActionStackRefactorAction(str, Enum):
    """The action that CloudFormation takes on the stack."""

    MOVE = "MOVE"
    CREATE = "CREATE"

    __str__ = str.__str__


ActionStackRefactorActionOrStr: TypeAlias = Annotated[
    ActionStackRefactorAction | str, open_enum_validator(ActionStackRefactorAction)
]
