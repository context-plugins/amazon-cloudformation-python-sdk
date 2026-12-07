from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusSuccess(str, Enum):
    """The status of the signal, which is either success or failure. A failure signal causes CloudFormation to
    immediately fail the stack creation or update."""

    SUCCESS = "SUCCESS"
    FAILURE = "FAILURE"

    __str__ = str.__str__


StatusSuccessOrStr: TypeAlias = Annotated[StatusSuccess | str, open_enum_validator(StatusSuccess)]
