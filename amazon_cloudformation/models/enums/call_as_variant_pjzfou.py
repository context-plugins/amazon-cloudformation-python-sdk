from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CallAsVariantPjzfou(str, Enum):
    """Specifies whether you are acting as an account administrator in the organization's management account or as a
    delegated administrator in a member account. Valid only if the StackSet uses service-managed permissions. By
    default, SELF is specified. Use SELF for StackSets with self-managed permissions. If you are signed in to the
    management account, specify SELF. If you are signed in to a delegated administrator account, specify
    DELEGATED_ADMIN. Your Amazon Web Services account must be registered as a delegated administrator in the management
    account. For more information, see Register a delegate"""

    SELF = "SELF"
    DELEGATED_ADMIN = "DELEGATED_ADMIN"

    __str__ = str.__str__


CallAsVariantPjzfouOrStr: TypeAlias = Annotated[CallAsVariantPjzfou | str, open_enum_validator(CallAsVariantPjzfou)]
