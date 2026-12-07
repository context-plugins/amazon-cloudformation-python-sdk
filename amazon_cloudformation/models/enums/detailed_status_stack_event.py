from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DetailedStatusStackEvent(str, Enum):
    """An optional field that contains information about the detailed status of the stack event. CONFIGURATION_COMPLETE
    - all of the resources in the stack have reached that event. For more information, see Understand CloudFormation
    stack creation events in the CloudFormation User Guide. VALIDATION_FAILED - template validation failed because of
    invalid properties in the template. The ResourceStatusReason field shows what properties are defined incorrectly."""

    CONFIGURATION_COMPLETE = "CONFIGURATION_COMPLETE"
    VALIDATION_FAILED = "VALIDATION_FAILED"

    __str__ = str.__str__


DetailedStatusStackEventOrStr: TypeAlias = Annotated[
    DetailedStatusStackEvent | str, open_enum_validator(DetailedStatusStackEvent)
]
