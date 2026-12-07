from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAwsCloudFormationResourceScanApi(str, Enum):
    """Status of the resource scan. IN_PROGRESS The resource scan is still in progress. COMPLETE The resource scan is
    complete. EXPIRED The resource scan has expired. FAILED The resource scan has failed."""

    IN_PROGRESS = "IN_PROGRESS"
    FAILED = "FAILED"
    COMPLETE = "COMPLETE"
    EXPIRED = "EXPIRED"

    __str__ = str.__str__


StatusAwsCloudFormationResourceScanApiOrStr: TypeAlias = Annotated[
    StatusAwsCloudFormationResourceScanApi | str, open_enum_validator(StatusAwsCloudFormationResourceScanApi)
]
