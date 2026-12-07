from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAwsCloudFormationStackSetOperationApi(str, Enum):
    """The status of the operation. FAILED: The operation exceeded the specified failure tolerance. The failure
    tolerance value that you've set for an operation is applied for each Region during stack create and update
    operations. If the number of failed stacks within a Region exceeds the failure tolerance, the status of the
    operation in the Region is set to FAILED. This in turn sets the status of the operation as a whole to FAILED, and
    CloudFormation cancels the operation in any remaining Regions. QUEUED: [Service-managed permissions] For automatic
    deployments that require a sequence of operations,"""

    RUNNING = "RUNNING"
    SUCCEEDED = "SUCCEEDED"
    FAILED = "FAILED"
    STOPPING = "STOPPING"
    STOPPED = "STOPPED"
    QUEUED = "QUEUED"

    __str__ = str.__str__


StatusAwsCloudFormationStackSetOperationApiOrStr: TypeAlias = Annotated[
    StatusAwsCloudFormationStackSetOperationApi | str, open_enum_validator(StatusAwsCloudFormationStackSetOperationApi)
]
