from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Capability(str, Enum):
    CAPABILITY_IAM = "CAPABILITY_IAM"
    CAPABILITY_NAMED_IAM = "CAPABILITY_NAMED_IAM"
    CAPABILITY_AUTO_EXPAND = "CAPABILITY_AUTO_EXPAND"

    __str__ = str.__str__


CapabilityOrStr: TypeAlias = Annotated[Capability | str, open_enum_validator(Capability)]
