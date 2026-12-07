from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DeprecatedStatusAwsCloudFormationTypeApi(str, Enum):
    """The deprecation status of the extension version. Valid values include: LIVE: The extension is activated or
    registered and can be used in CloudFormation operations, dependent on its provisioning behavior and visibility
    scope. DEPRECATED: The extension has been deactivated or deregistered and can no longer be used in CloudFormation
    operations. For public third-party extensions, CloudFormation returns null."""

    LIVE = "LIVE"
    DEPRECATED = "DEPRECATED"

    __str__ = str.__str__


DeprecatedStatusAwsCloudFormationTypeApiOrStr: TypeAlias = Annotated[
    DeprecatedStatusAwsCloudFormationTypeApi | str, open_enum_validator(DeprecatedStatusAwsCloudFormationTypeApi)
]
