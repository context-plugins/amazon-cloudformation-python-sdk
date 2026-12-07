from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ResourceStatus(str, Enum):
    """Status of the processing of a resource in a generated template. InProgress The resource processing is still in
    progress. Complete The resource processing is complete. Pending The resource processing is pending. Failed The
    resource processing has failed."""

    PENDING = "PENDING"
    IN_PROGRESS = "IN_PROGRESS"
    FAILED = "FAILED"
    COMPLETE = "COMPLETE"

    __str__ = str.__str__


ResourceStatusOrStr: TypeAlias = Annotated[ResourceStatus | str, open_enum_validator(ResourceStatus)]
