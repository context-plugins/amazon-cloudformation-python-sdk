from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DetailedStatusAwsCloudFormationStackInstanceApi(str, Enum):
    """CANCELLED: The operation in the specified account and Region has been canceled. This is either because a user has
    stopped the StackSet operation, or because the failure tolerance of the StackSet operation has been exceeded.
    FAILED: The operation in the specified account and Region failed. If the StackSet operation fails in enough accounts
    within a Region, the failure tolerance for the StackSet operation as a whole might be exceeded. FAILED_IMPORT: The
    import of the stack instance in the specified account and Region failed and left the stack in an unstable state.
    Once the issues causing the fai"""

    PENDING = "PENDING"
    RUNNING = "RUNNING"
    SUCCEEDED = "SUCCEEDED"
    FAILED = "FAILED"
    CANCELLED = "CANCELLED"
    INOPERABLE = "INOPERABLE"
    SKIPPED_SUSPENDED_ACCOUNT = "SKIPPED_SUSPENDED_ACCOUNT"
    FAILED_IMPORT = "FAILED_IMPORT"

    __str__ = str.__str__


DetailedStatusAwsCloudFormationStackInstanceApiOrStr: TypeAlias = Annotated[
    DetailedStatusAwsCloudFormationStackInstanceApi | str,
    open_enum_validator(DetailedStatusAwsCloudFormationStackInstanceApi),
]
