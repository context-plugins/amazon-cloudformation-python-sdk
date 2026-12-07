from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DeprecatedStatusVariantIsolua(str, Enum):
    """The deprecation status of the extension that you want to get summary information about. Valid values include:
    LIVE: The extension is registered for use in CloudFormation operations. DEPRECATED: The extension has been
    deregistered and can no longer be used in CloudFormation operations."""

    LIVE = "LIVE"
    DEPRECATED = "DEPRECATED"

    __str__ = str.__str__


DeprecatedStatusVariantIsoluaOrStr: TypeAlias = Annotated[
    DeprecatedStatusVariantIsolua | str, open_enum_validator(DeprecatedStatusVariantIsolua)
]
