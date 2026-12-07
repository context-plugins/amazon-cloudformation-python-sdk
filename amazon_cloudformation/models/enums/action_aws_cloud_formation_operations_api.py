from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ActionAwsCloudFormationOperationsApi(str, Enum):
    """The action that invoked the Hook."""

    CREATE = "CREATE"
    UPDATE = "UPDATE"
    DELETE = "DELETE"
    IMPORT = "IMPORT"

    __str__ = str.__str__


ActionAwsCloudFormationOperationsApiOrStr: TypeAlias = Annotated[
    ActionAwsCloudFormationOperationsApi | str, open_enum_validator(ActionAwsCloudFormationOperationsApi)
]
