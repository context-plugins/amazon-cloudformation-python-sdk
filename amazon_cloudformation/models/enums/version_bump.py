from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class VersionBump(str, Enum):
    """Manually updates a previously-activated type to a new major or minor version, if available. You can also use this
    parameter to update the value of AutoUpdate. MAJOR: CloudFormation updates the extension to the newest major
    version, if one is available. MINOR: CloudFormation updates the extension to the newest minor version, if one is
    available."""

    MAJOR = "MAJOR"
    MINOR = "MINOR"

    __str__ = str.__str__


VersionBumpOrStr: TypeAlias = Annotated[VersionBump | str, open_enum_validator(VersionBump)]
