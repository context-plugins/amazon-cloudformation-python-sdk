from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StackDriftStatus(str, Enum):
    """The drift status of the stack when the change set was created. Valid values: DRIFTED – The stack has drifted from
    its last deployment. IN_SYNC – The stack is in sync with its last deployment. NOT_CHECKED – CloudFormation doesn’t
    currently return this value. UNKNOWN – The drift status could not be determined. Only present for drift-aware change
    sets."""

    DRIFTED = "DRIFTED"
    IN_SYNC = "IN_SYNC"
    UNKNOWN = "UNKNOWN"
    NOT_CHECKED = "NOT_CHECKED"

    __str__ = str.__str__


StackDriftStatusOrStr: TypeAlias = Annotated[StackDriftStatus | str, open_enum_validator(StackDriftStatus)]
