from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAwsCloudFormationOperationsApi(str, Enum):
    """The status of the account gate function. SUCCEEDED: The account gate function has determined that the account and
    Region passes any requirements for a StackSet operation to occur. CloudFormation proceeds with the stack operation
    in that account and Region. FAILED: The account gate function has determined that the account and Region doesn't
    meet the requirements for a StackSet operation to occur. CloudFormation cancels the StackSet operation in that
    account and Region, and sets the StackSet operation result status for that account and Region to FAILED. SKIPPED:
    CloudFormation has skipped callin"""

    SUCCEEDED = "SUCCEEDED"
    FAILED = "FAILED"
    SKIPPED = "SKIPPED"

    __str__ = str.__str__


StatusAwsCloudFormationOperationsApiOrStr: TypeAlias = Annotated[
    StatusAwsCloudFormationOperationsApi | str, open_enum_validator(StatusAwsCloudFormationOperationsApi)
]
