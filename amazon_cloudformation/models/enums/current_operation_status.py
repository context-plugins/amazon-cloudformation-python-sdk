from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CurrentOperationStatus(str, Enum):
    """Reserved for use by the CloudFormation CLI."""

    PENDING = "PENDING"
    IN_PROGRESS = "IN_PROGRESS"
    SUCCESS = "SUCCESS"
    FAILED = "FAILED"

    __str__ = str.__str__


CurrentOperationStatusOrStr: TypeAlias = Annotated[
    CurrentOperationStatus | str, open_enum_validator(CurrentOperationStatus)
]
