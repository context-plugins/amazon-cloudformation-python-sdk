from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .stack_set_auto_deployment_target_summary import (
    StackSetAutoDeploymentTargetSummary,
    StackSetAutoDeploymentTargetSummaryDict,
)


class ListStackSetAutoDeploymentTargetsOutput(SdkBaseModel):
    summaries: Optional[list[StackSetAutoDeploymentTargetSummary]] = Field(default=UNSET, alias="Summaries")
    """An array of summaries of the deployment targets for the StackSet."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If the request doesn't return all the remaining results, NextToken is set to a token. To retrieve the next set of
    results, call ListStackSetAutoDeploymentTargets again and use that value for the NextToken parameter. If the request
    returns all results, NextToken is set to an empty string."""


class ListStackSetAutoDeploymentTargetsOutputDict(TypedDict):
    summaries: NotRequired[list[StackSetAutoDeploymentTargetSummaryDict]]
    next_token: NotRequired[str]
