from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.execution_status_filter import ExecutionStatusFilterOrStr


class ListStackRefactorsInput(SdkBaseModel):
    execution_status_filter: Optional[list[ExecutionStatusFilterOrStr]] = Field(
        default=UNSET, alias="ExecutionStatusFilter"
    )
    """Execution status to use as a filter. Specify one or more execution status codes to list only stack refactors with
    the specified execution status codes."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token for the next set of items to return. (You received this token from a previous call.)"""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of results to be returned with a single call. If the number of available results exceeds this
    maximum, the response includes a NextToken value that you can assign to the NextToken request parameter to get the
    next set of results."""


class ListStackRefactorsInputDict(TypedDict):
    execution_status_filter: NotRequired[list[ExecutionStatusFilterOrStr]]
    next_token: NotRequired[str]
    max_results: NotRequired[int]
