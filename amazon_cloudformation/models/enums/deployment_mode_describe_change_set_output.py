from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DeploymentModeDescribeChangeSetOutput(str, Enum):
    """The deployment mode specified when the change set was created. Valid value is REVERT_DRIFT. Only present for
    drift-aware change sets."""

    REVERT_DRIFT = "REVERT_DRIFT"

    __str__ = str.__str__


DeploymentModeDescribeChangeSetOutputOrStr: TypeAlias = Annotated[
    DeploymentModeDescribeChangeSetOutput | str, open_enum_validator(DeploymentModeDescribeChangeSetOutput)
]
