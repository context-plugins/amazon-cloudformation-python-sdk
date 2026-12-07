from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CallAsAwsCloudFormationStacksApi(str, Enum):
    """By default, SELF is specified. Use SELF for StackSets with self-managed permissions. If you are signed in to the
    management account, specify SELF. For service managed StackSets, specify DELEGATED_ADMIN."""

    SELF = "SELF"
    DELEGATED_ADMIN = "DELEGATED_ADMIN"

    __str__ = str.__str__


CallAsAwsCloudFormationStacksApiOrStr: TypeAlias = Annotated[
    CallAsAwsCloudFormationStacksApi | str, open_enum_validator(CallAsAwsCloudFormationStacksApi)
]
