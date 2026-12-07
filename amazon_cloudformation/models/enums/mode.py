from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Mode(str, Enum):
    """Specifies the deployment mode for the stack operation. Possible values are: STANDARD - Use the standard
    deployment behavior, ensuring resources are ready to serve traffic before completing the operation. This is the
    default. You do not need to specify this value explicitly. EXPRESS - Complete the stack operation when resource
    configuration is applied, without waiting for resources to become ready to serve traffic. Resources continue
    becoming ready in the background."""

    STANDARD = "STANDARD"
    EXPRESS = "EXPRESS"

    __str__ = str.__str__


ModeOrStr: TypeAlias = Annotated[Mode | str, open_enum_validator(Mode)]
