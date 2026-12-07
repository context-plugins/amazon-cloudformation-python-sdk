from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class StackSetAutoDeploymentTargetSummary(SdkBaseModel):
    organizational_unit_id: Optional[str] = Field(default=UNSET, alias="OrganizationalUnitId")
    """The organization root ID or organizational unit (OU) IDs where the StackSet is targeted."""

    regions: Optional[list[str]] = Field(default=UNSET, alias="Regions")
    """The list of Regions targeted for this organization or OU."""


class StackSetAutoDeploymentTargetSummaryDict(TypedDict):
    organizational_unit_id: NotRequired[str]
    regions: NotRequired[list[str]]
