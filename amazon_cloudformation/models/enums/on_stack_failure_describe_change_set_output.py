from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class OnStackFailureDescribeChangeSetOutput(str, Enum):
    """Determines what action will be taken if stack creation fails. When this parameter is specified, the
    DisableRollback parameter to the ExecuteChangeSet API operation must not be specified. This must be one of these
    values: DELETE - Deletes the change set if the stack creation fails. This is only valid when the ChangeSetType
    parameter is set to CREATE. If the deletion of the stack fails, the status of the stack is DELETE_FAILED. DO_NOTHING
    - if the stack creation fails, do nothing. This is equivalent to specifying true for the DisableRollback parameter
    to the ExecuteChangeSet API operation. ROLLB"""

    DO_NOTHING = "DO_NOTHING"
    ROLLBACK = "ROLLBACK"
    DELETE = "DELETE"

    __str__ = str.__str__


OnStackFailureDescribeChangeSetOutputOrStr: TypeAlias = Annotated[
    OnStackFailureDescribeChangeSetOutput | str, open_enum_validator(OnStackFailureDescribeChangeSetOutput)
]
