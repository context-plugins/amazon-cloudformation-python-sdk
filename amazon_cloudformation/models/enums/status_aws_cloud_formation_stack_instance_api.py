from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAwsCloudFormationStackInstanceApi(str, Enum):
    """The status of the stack instance, in terms of its synchronization with its associated stack set. INOPERABLE: A
    DeleteStackInstances operation has failed and left the stack in an unstable state. Stacks in this state are excluded
    from further UpdateStackSet operations. You might need to perform a DeleteStackInstances operation, with
    RetainStacks set to true, to delete the stack instance, and then delete the stack manually. INOPERABLE can be
    returned here when the cause is a failed import. If it's due to a failed import, the operation can be retried once
    the failures are fixed. To see if this is"""

    CURRENT = "CURRENT"
    OUTDATED = "OUTDATED"
    INOPERABLE = "INOPERABLE"

    __str__ = str.__str__


StatusAwsCloudFormationStackInstanceApiOrStr: TypeAlias = Annotated[
    StatusAwsCloudFormationStackInstanceApi | str, open_enum_validator(StatusAwsCloudFormationStackInstanceApi)
]
