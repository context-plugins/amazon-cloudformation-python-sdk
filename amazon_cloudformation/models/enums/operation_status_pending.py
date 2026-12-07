from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class OperationStatusPending(str, Enum):
    """Reserved for use by the CloudFormation CLI."""

    PENDING = "PENDING"
    IN_PROGRESS = "IN_PROGRESS"
    SUCCESS = "SUCCESS"
    FAILED = "FAILED"

    __str__ = str.__str__


OperationStatusPendingOrStr: TypeAlias = Annotated[
    OperationStatusPending | str, open_enum_validator(OperationStatusPending)
]
