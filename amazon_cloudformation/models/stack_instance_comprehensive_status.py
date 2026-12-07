from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.detailed_status_aws_cloud_formation_stack_instance_api import (
    DetailedStatusAwsCloudFormationStackInstanceApiOrStr,
)


class StackInstanceComprehensiveStatus(SdkBaseModel):
    detailed_status: Optional[DetailedStatusAwsCloudFormationStackInstanceApiOrStr] = Field(
        default=UNSET, alias="DetailedStatus"
    )
    """CANCELLED: The operation in the specified account and Region has been canceled. This is either because a user has
    stopped the StackSet operation, or because the failure tolerance of the StackSet operation has been exceeded.
    FAILED: The operation in the specified account and Region failed. If the StackSet operation fails in enough accounts
    within a Region, the failure tolerance for the StackSet operation as a whole might be exceeded. FAILED_IMPORT: The
    import of the stack instance in the specified account and Region failed and left the stack in an unstable state.
    Once the issues causing the fai"""


class StackInstanceComprehensiveStatusDict(TypedDict):
    detailed_status: NotRequired[DetailedStatusAwsCloudFormationStackInstanceApiOrStr]
