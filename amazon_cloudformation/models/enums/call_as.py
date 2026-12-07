from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CallAs(str, Enum):
    """[Service-managed permissions] Specifies whether you are acting as an account administrator in the organization's
    management account or as a delegated administrator in a member account. By default, SELF is specified. If you are
    signed in to the management account, specify SELF. If you are signed in to a delegated administrator account,
    specify DELEGATED_ADMIN. Your Amazon Web Services account must be registered as a delegated administrator in the
    management account. For more information, see Register a delegated administrator in the CloudFormation User
    Guide."""

    SELF = "SELF"
    DELEGATED_ADMIN = "DELEGATED_ADMIN"

    __str__ = str.__str__


CallAsOrStr: TypeAlias = Annotated[CallAs | str, open_enum_validator(CallAs)]
