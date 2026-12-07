from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CallAsVariantRhnbma(str, Enum):
    """[Service-managed permissions] Specifies whether you are acting as an account administrator in the management
    account or as a delegated administrator in a member account. By default, SELF is specified. Use SELF for StackSets
    with self-managed permissions. If you are signed in to the management account, specify SELF. If you are signed in to
    a delegated administrator account, specify DELEGATED_ADMIN. Your Amazon Web Services account must be registered as a
    delegated administrator in the management account. For more information, see Register a delegated administrator in
    the CloudFormation User Gui"""

    SELF = "SELF"
    DELEGATED_ADMIN = "DELEGATED_ADMIN"

    __str__ = str.__str__


CallAsVariantRhnbmaOrStr: TypeAlias = Annotated[CallAsVariantRhnbma | str, open_enum_validator(CallAsVariantRhnbma)]
