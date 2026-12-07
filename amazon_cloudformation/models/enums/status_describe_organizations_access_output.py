from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusDescribeOrganizationsAccessOutput(str, Enum):
    """Presents the status of the OrganizationAccess."""

    ENABLED = "ENABLED"
    DISABLED = "DISABLED"
    DISABLED_PERMANENTLY = "DISABLED_PERMANENTLY"

    __str__ = str.__str__


StatusDescribeOrganizationsAccessOutputOrStr: TypeAlias = Annotated[
    StatusDescribeOrganizationsAccessOutput | str, open_enum_validator(StatusDescribeOrganizationsAccessOutput)
]
