from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_describe_organizations_access_output import StatusDescribeOrganizationsAccessOutputOrStr


class DescribeOrganizationsAccessOutput(SdkBaseModel):
    status: Optional[StatusDescribeOrganizationsAccessOutputOrStr] = Field(default=UNSET, alias="Status")
    """Presents the status of the OrganizationAccess."""


class DescribeOrganizationsAccessOutputDict(TypedDict):
    status: NotRequired[StatusDescribeOrganizationsAccessOutputOrStr]
