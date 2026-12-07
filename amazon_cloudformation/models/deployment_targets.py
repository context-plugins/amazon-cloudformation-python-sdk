from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.account_filter_type import AccountFilterTypeOrStr


class DeploymentTargets(SdkBaseModel):
    accounts: Optional[list[str]] = Field(default=UNSET, alias="Accounts")
    """The Amazon Web Services account IDs where you want to perform stack operations. How these accounts are used
    depends on the AccountFilterType property. If you have many account numbers, you can provide those accounts using
    the AccountsUrl property instead."""

    accounts_url: Optional[str] = Field(default=UNSET, alias="AccountsUrl")
    """The Amazon S3 URL path to a file that contains a list of Amazon Web Services account IDs. The file format must be
    either .csv or .txt, and the data can be comma-separated or new-line-separated. There is currently a 10MB limit for
    the data (approximately 800,000 accounts). This property serves the same purpose as Accounts but allows you to
    specify a large number of accounts."""

    organizational_unit_ids: Optional[list[str]] = Field(default=UNSET, alias="OrganizationalUnitIds")
    """The organization root ID or organizational unit (OU) IDs where you want to perform stack operations.
    CloudFormation will perform operations on accounts within these OUs and their child OUs."""

    account_filter_type: Optional[AccountFilterTypeOrStr] = Field(default=UNSET, alias="AccountFilterType")
    """Refines which accounts will have stack operations performed on them by specifying how to use the Accounts and
    OrganizationalUnitIds properties together. The following values determine how CloudFormation selects target
    accounts: INTERSECTION: Performs stack operations only on specific individual accounts within the selected OUs. Only
    accounts that are both specified in the Accounts property and belong to the specified OUs will be targeted.
    DIFFERENCE: Performs stack operations on all accounts in the selected OUs except for specific accounts listed in the
    Accounts property. This enables you to e"""


class DeploymentTargetsDict(TypedDict):
    accounts: NotRequired[list[str]]
    accounts_url: NotRequired[str]
    organizational_unit_ids: NotRequired[list[str]]
    account_filter_type: NotRequired[AccountFilterTypeOrStr]
