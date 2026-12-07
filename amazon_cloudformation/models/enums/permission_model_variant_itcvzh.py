from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PermissionModelVariantItcvzh(str, Enum):
    """Describes how the IAM roles required for StackSet operations are created. With self-managed permissions, you must
    create the administrator and execution roles required to deploy to target accounts. For more information, see Grant
    self-managed permissions. With service-managed permissions, StackSets automatically creates the IAM roles required
    to deploy to accounts managed by Organizations. For more information, see Activate trusted access for StackSets with
    Organizations."""

    SERVICE_MANAGED = "SERVICE_MANAGED"
    SELF_MANAGED = "SELF_MANAGED"

    __str__ = str.__str__


PermissionModelVariantItcvzhOrStr: TypeAlias = Annotated[
    PermissionModelVariantItcvzh | str, open_enum_validator(PermissionModelVariantItcvzh)
]
