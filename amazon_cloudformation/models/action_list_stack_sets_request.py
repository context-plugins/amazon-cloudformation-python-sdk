from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.call_as_variant_rhnbma import CallAsVariantRhnbmaOrStr
from .enums.status_variant_jjftig import StatusVariantJjftigOrStr


class ActionListStackSetsRequest(SdkBaseModel):
    action: Literal["ListStackSets"] = Field(default="ListStackSets", alias="Action")
    version: Literal["2010-05-15"] = Field(default="2010-05-15", alias="Version")
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token for the next set of items to return. (You received this token from a previous call.)"""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of results to be returned with a single call. If the number of available results exceeds this
    maximum, the response includes a NextToken value that you can assign to the NextToken request parameter to get the
    next set of results."""

    status: Optional[StatusVariantJjftigOrStr] = Field(default=UNSET, alias="Status")
    """The status of the StackSets that you want to get summary information about."""

    call_as: Optional[CallAsVariantRhnbmaOrStr] = Field(default=UNSET, alias="CallAs")
    """[Service-managed permissions] Specifies whether you are acting as an account administrator in the management
    account or as a delegated administrator in a member account. By default, SELF is specified. Use SELF for StackSets
    with self-managed permissions. If you are signed in to the management account, specify SELF. If you are signed in to
    a delegated administrator account, specify DELEGATED_ADMIN. Your Amazon Web Services account must be registered as a
    delegated administrator in the management account. For more information, see Register a delegated administrator in
    the CloudFormation User Gui"""


class ActionListStackSetsRequestDict(TypedDict):
    action: Literal["ListStackSets"]
    version: Literal["2010-05-15"]
    next_token: NotRequired[str]
    max_results: NotRequired[int]
    status: NotRequired[StatusVariantJjftigOrStr]
    call_as: NotRequired[CallAsVariantRhnbmaOrStr]
