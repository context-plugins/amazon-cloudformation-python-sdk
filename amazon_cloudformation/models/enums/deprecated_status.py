from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DeprecatedStatus(str, Enum):
    """The deprecation status of the extension versions that you want to get summary information about. Valid values
    include: LIVE: The extension version is registered and can be used in CloudFormation operations, dependent on its
    provisioning behavior and visibility scope. DEPRECATED: The extension version has been deregistered and can no
    longer be used in CloudFormation operations. The default is LIVE."""

    LIVE = "LIVE"
    DEPRECATED = "DEPRECATED"

    __str__ = str.__str__


DeprecatedStatusOrStr: TypeAlias = Annotated[DeprecatedStatus | str, open_enum_validator(DeprecatedStatus)]
