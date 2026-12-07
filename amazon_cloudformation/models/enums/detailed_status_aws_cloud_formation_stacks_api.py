from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DetailedStatusAwsCloudFormationStacksApi(str, Enum):
    """The detailed status of the resource or stack. If CONFIGURATION_COMPLETE is present, the resource or resource
    configuration phase has completed and the stabilization of the resources is in progress. The StackSets
    CONFIGURATION_COMPLETE when all of the resources in the stack have reached that event. For more information, see
    Understand CloudFormation stack creation events in the CloudFormation User Guide."""

    CONFIGURATION_COMPLETE = "CONFIGURATION_COMPLETE"
    VALIDATION_FAILED = "VALIDATION_FAILED"

    __str__ = str.__str__


DetailedStatusAwsCloudFormationStacksApiOrStr: TypeAlias = Annotated[
    DetailedStatusAwsCloudFormationStacksApi | str, open_enum_validator(DetailedStatusAwsCloudFormationStacksApi)
]
