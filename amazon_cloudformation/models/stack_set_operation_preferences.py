from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.concurrency_mode import ConcurrencyModeOrStr
from .enums.region_concurrency_type import RegionConcurrencyTypeOrStr


class StackSetOperationPreferences(SdkBaseModel):
    region_concurrency_type: Optional[RegionConcurrencyTypeOrStr] = Field(default=UNSET, alias="RegionConcurrencyType")
    """The concurrency type of deploying StackSets operations in Regions, could be in parallel or one Region at a
    time."""

    region_order: Optional[list[str]] = Field(default=UNSET, alias="RegionOrder")
    """The order of the Regions where you want to perform the stack operation."""

    failure_tolerance_count: Optional[int] = Field(default=UNSET, alias="FailureToleranceCount")
    """The number of accounts per Region this operation can fail in before CloudFormation stops the operation in that
    Region. If the operation is stopped in a Region, CloudFormation doesn't attempt the operation in any subsequent
    Regions. You can specify either FailureToleranceCount or FailureTolerancePercentage, but not both. By default, 0 is
    specified."""

    failure_tolerance_percentage: Optional[int] = Field(default=UNSET, alias="FailureTolerancePercentage")
    """The percentage of accounts per Region this stack operation can fail in before CloudFormation stops the operation
    in that Region. If the operation is stopped in a Region, CloudFormation doesn't attempt the operation in any
    subsequent Regions. When calculating the number of accounts based on the specified percentage, CloudFormation rounds
    down to the next whole number. You can specify either FailureToleranceCount or FailureTolerancePercentage, but not
    both. By default, 0 is specified."""

    max_concurrent_count: Optional[int] = Field(default=UNSET, alias="MaxConcurrentCount")
    """The maximum number of accounts in which to perform this operation at one time. This can depend on the value of
    FailureToleranceCount depending on your ConcurrencyMode. MaxConcurrentCount is at most one more than the
    FailureToleranceCount if you're using STRICT_FAILURE_TOLERANCE. Note that this setting lets you specify the maximum
    for operations. For large deployments, under certain circumstances the actual number of accounts acted upon
    concurrently may be lower due to service throttling. You can specify either MaxConcurrentCount or
    MaxConcurrentPercentage, but not both. By default, 1 is specif"""

    max_concurrent_percentage: Optional[int] = Field(default=UNSET, alias="MaxConcurrentPercentage")
    """The maximum percentage of accounts in which to perform this operation at one time. When calculating the number of
    accounts based on the specified percentage, CloudFormation rounds down to the next whole number. This is true except
    in cases where rounding down would result is zero. In this case, CloudFormation sets the number as one instead. Note
    that this setting lets you specify the maximum for operations. For large deployments, under certain circumstances
    the actual number of accounts acted upon concurrently may be lower due to service throttling. You can specify either
    MaxConcurrentCount or"""

    concurrency_mode: Optional[ConcurrencyModeOrStr] = Field(default=UNSET, alias="ConcurrencyMode")
    """Specifies how the concurrency level behaves during the operation execution. STRICT_FAILURE_TOLERANCE: This option
    dynamically lowers the concurrency level to ensure the number of failed accounts never exceeds the value of
    FailureToleranceCount +1. The initial actual concurrency is set to the lower of either the value of the
    MaxConcurrentCount, or the value of FailureToleranceCount +1. The actual concurrency is then reduced proportionally
    by the number of failures. This is the default behavior. If failure tolerance or Maximum concurrent accounts are set
    to percentages, the behavior is similar."""


class StackSetOperationPreferencesDict(TypedDict):
    region_concurrency_type: NotRequired[RegionConcurrencyTypeOrStr]
    region_order: NotRequired[list[str]]
    failure_tolerance_count: NotRequired[int]
    failure_tolerance_percentage: NotRequired[int]
    max_concurrent_count: NotRequired[int]
    max_concurrent_percentage: NotRequired[int]
    concurrency_mode: NotRequired[ConcurrencyModeOrStr]
