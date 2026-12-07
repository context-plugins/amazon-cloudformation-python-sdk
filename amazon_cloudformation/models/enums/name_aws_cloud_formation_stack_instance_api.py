from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class NameAwsCloudFormationStackInstanceApi(str, Enum):
    """The type of filter to apply."""

    DETAILED_STATUS = "DETAILED_STATUS"
    LAST_OPERATION_ID = "LAST_OPERATION_ID"
    DRIFT_STATUS = "DRIFT_STATUS"

    __str__ = str.__str__


NameAwsCloudFormationStackInstanceApiOrStr: TypeAlias = Annotated[
    NameAwsCloudFormationStackInstanceApi | str, open_enum_validator(NameAwsCloudFormationStackInstanceApi)
]
