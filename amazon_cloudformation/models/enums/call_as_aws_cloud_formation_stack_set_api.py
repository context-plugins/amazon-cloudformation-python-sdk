from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CallAsAwsCloudFormationStackSetApi(str, Enum):
    """Specifies whether you are acting as an account administrator in the organization's management account or as a
    delegated administrator in a member account. By default, SELF is specified. Use SELF for StackSets with self-managed
    permissions. To create a StackSet with service-managed permissions while signed in to the management account,
    specify SELF. To create a StackSet with service-managed permissions while signed in to a delegated administrator
    account, specify DELEGATED_ADMIN. Your Amazon Web Services account must be registered as a delegated admin in the
    management account. For more informa"""

    SELF = "SELF"
    DELEGATED_ADMIN = "DELEGATED_ADMIN"

    __str__ = str.__str__


CallAsAwsCloudFormationStackSetApiOrStr: TypeAlias = Annotated[
    CallAsAwsCloudFormationStackSetApi | str, open_enum_validator(CallAsAwsCloudFormationStackSetApi)
]
