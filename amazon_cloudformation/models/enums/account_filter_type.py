from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AccountFilterType(str, Enum):
    """Refines which accounts will have stack operations performed on them by specifying how to use the Accounts and
    OrganizationalUnitIds properties together. The following values determine how CloudFormation selects target
    accounts: INTERSECTION: Performs stack operations only on specific individual accounts within the selected OUs. Only
    accounts that are both specified in the Accounts property and belong to the specified OUs will be targeted.
    DIFFERENCE: Performs stack operations on all accounts in the selected OUs except for specific accounts listed in the
    Accounts property. This enables you to e"""

    NONE = "NONE"
    INTERSECTION = "INTERSECTION"
    DIFFERENCE = "DIFFERENCE"
    UNION = "UNION"

    __str__ = str.__str__


AccountFilterTypeOrStr: TypeAlias = Annotated[AccountFilterType | str, open_enum_validator(AccountFilterType)]
