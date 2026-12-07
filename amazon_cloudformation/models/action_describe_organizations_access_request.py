from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.call_as import CallAsOrStr


class ActionDescribeOrganizationsAccessRequest(SdkBaseModel):
    action: Literal["DescribeOrganizationsAccess"] = Field(default="DescribeOrganizationsAccess", alias="Action")
    version: Literal["2010-05-15"] = Field(default="2010-05-15", alias="Version")
    call_as: Optional[CallAsOrStr] = Field(default=UNSET, alias="CallAs")
    """[Service-managed permissions] Specifies whether you are acting as an account administrator in the organization's
    management account or as a delegated administrator in a member account. By default, SELF is specified. If you are
    signed in to the management account, specify SELF. If you are signed in to a delegated administrator account,
    specify DELEGATED_ADMIN. Your Amazon Web Services account must be registered as a delegated administrator in the
    management account. For more information, see Register a delegated administrator in the CloudFormation User
    Guide."""


class ActionDescribeOrganizationsAccessRequestDict(TypedDict):
    action: Literal["DescribeOrganizationsAccess"]
    version: Literal["2010-05-15"]
    call_as: NotRequired[CallAsOrStr]
