from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class BeforeValueFrom(str, Enum):
    """Indicates the source of the before value. Valid values: ACTUAL_STATE – The before value represents current actual
    state. PREVIOUS_DEPLOYMENT_STATE – The before value represents the previous CloudFormation deployment state. Only
    present for drift-aware change sets."""

    PREVIOUS_DEPLOYMENT_STATE = "PREVIOUS_DEPLOYMENT_STATE"
    ACTUAL_STATE = "ACTUAL_STATE"

    __str__ = str.__str__


BeforeValueFromOrStr: TypeAlias = Annotated[BeforeValueFrom | str, open_enum_validator(BeforeValueFrom)]
