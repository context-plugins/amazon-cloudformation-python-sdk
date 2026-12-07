from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Detection(str, Enum):
    """The detection type is one of the following: Auto: CloudFormation figured out the mapping on its own. Manual: The
    customer provided the mapping in the ResourceMapping parameter."""

    AUTO = "AUTO"
    MANUAL = "MANUAL"

    __str__ = str.__str__


DetectionOrStr: TypeAlias = Annotated[Detection | str, open_enum_validator(Detection)]
