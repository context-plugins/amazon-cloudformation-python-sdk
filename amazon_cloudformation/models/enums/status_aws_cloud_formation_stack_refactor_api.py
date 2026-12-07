from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAwsCloudFormationStackRefactorApi(str, Enum):
    """The stack refactor operation status that's provided after calling the CreateStackRefactor action."""

    CREATE_IN_PROGRESS = "CREATE_IN_PROGRESS"
    CREATE_COMPLETE = "CREATE_COMPLETE"
    CREATE_FAILED = "CREATE_FAILED"
    DELETE_IN_PROGRESS = "DELETE_IN_PROGRESS"
    DELETE_COMPLETE = "DELETE_COMPLETE"
    DELETE_FAILED = "DELETE_FAILED"

    __str__ = str.__str__


StatusAwsCloudFormationStackRefactorApiOrStr: TypeAlias = Annotated[
    StatusAwsCloudFormationStackRefactorApi | str, open_enum_validator(StatusAwsCloudFormationStackRefactorApi)
]
