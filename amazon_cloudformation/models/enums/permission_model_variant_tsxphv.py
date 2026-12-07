from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PermissionModelVariantTsxphv(str, Enum):
    """Describes how the IAM roles required for StackSet operations are created. You cannot modify PermissionModel if
    there are stack instances associated with your stack set. With self-managed permissions, you must create the
    administrator and execution roles required to deploy to target accounts. For more information, see Grant
    self-managed permissions. With service-managed permissions, StackSets automatically creates the IAM roles required
    to deploy to accounts managed by Organizations. For more information, see Activate trusted access for StackSets with
    Organizations."""

    SERVICE_MANAGED = "SERVICE_MANAGED"
    SELF_MANAGED = "SELF_MANAGED"

    __str__ = str.__str__


PermissionModelVariantTsxphvOrStr: TypeAlias = Annotated[
    PermissionModelVariantTsxphv | str, open_enum_validator(PermissionModelVariantTsxphv)
]
