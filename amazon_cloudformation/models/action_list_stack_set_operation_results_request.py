from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.call_as_variant_lzhhnh import CallAsVariantLzhhnhOrStr
from .operation_result_filter import OperationResultFilter, OperationResultFilterDict


class ActionListStackSetOperationResultsRequest(SdkBaseModel):
    action: Literal["ListStackSetOperationResults"] = Field(default="ListStackSetOperationResults", alias="Action")
    version: Literal["2010-05-15"] = Field(default="2010-05-15", alias="Version")
    stack_set_name: str = Field(alias="StackSetName")
    """The name or unique ID of the StackSet that you want to get operation results for."""

    operation_id: str = Field(alias="OperationId")
    """The ID of the StackSet operation."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token for the next set of items to return. (You received this token from a previous call.)"""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of results to be returned with a single call. If the number of available results exceeds this
    maximum, the response includes a NextToken value that you can assign to the NextToken request parameter to get the
    next set of results."""

    call_as: Optional[CallAsVariantLzhhnhOrStr] = Field(default=UNSET, alias="CallAs")
    """[Service-managed permissions] Specifies whether you are acting as an account administrator in the organization's
    management account or as a delegated administrator in a member account. By default, SELF is specified. Use SELF for
    StackSets with self-managed permissions. If you are signed in to the management account, specify SELF. If you are
    signed in to a delegated administrator account, specify DELEGATED_ADMIN. Your Amazon Web Services account must be
    registered as a delegated administrator in the management account. For more information, see Register a delegated
    administrator in the CloudFor"""

    filters: Optional[list[OperationResultFilter]] = Field(default=UNSET, alias="Filters")
    """The filter to apply to operation results."""


class ActionListStackSetOperationResultsRequestDict(TypedDict):
    action: Literal["ListStackSetOperationResults"]
    version: Literal["2010-05-15"]
    stack_set_name: str
    operation_id: str
    next_token: NotRequired[str]
    max_results: NotRequired[int]
    call_as: NotRequired[CallAsVariantLzhhnhOrStr]
    filters: NotRequired[list[OperationResultFilterDict]]
