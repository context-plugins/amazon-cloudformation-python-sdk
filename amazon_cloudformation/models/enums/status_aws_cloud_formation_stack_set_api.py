from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAwsCloudFormationStackSetApi(str, Enum):
    """The status of the StackSet."""

    ACTIVE = "ACTIVE"
    DELETED = "DELETED"

    __str__ = str.__str__


StatusAwsCloudFormationStackSetApiOrStr: TypeAlias = Annotated[
    StatusAwsCloudFormationStackSetApi | str, open_enum_validator(StatusAwsCloudFormationStackSetApi)
]
