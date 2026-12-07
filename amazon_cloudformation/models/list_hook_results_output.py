from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.target_type_list_hook_results_output import TargetTypeListHookResultsOutputOrStr
from .hook_result_summary import HookResultSummary, HookResultSummaryDict


class ListHookResultsOutput(SdkBaseModel):
    target_type: Optional[TargetTypeListHookResultsOutputOrStr] = Field(default=UNSET, alias="TargetType")
    """The target type."""

    target_id: Optional[str] = Field(default=UNSET, alias="TargetId")
    """The unique identifier of the Hook invocation target."""

    hook_results: Optional[list[HookResultSummary]] = Field(default=UNSET, alias="HookResults")
    """A list of HookResultSummary structures that provides the status and Hook status reason for each Hook invocation
    for the specified target."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """Pagination token, null or empty if no more results."""


class ListHookResultsOutputDict(TypedDict):
    target_type: NotRequired[TargetTypeListHookResultsOutputOrStr]
    target_id: NotRequired[str]
    hook_results: NotRequired[list[HookResultSummaryDict]]
    next_token: NotRequired[str]
