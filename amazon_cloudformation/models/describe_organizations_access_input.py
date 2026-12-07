from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.call_as import CallAsOrStr


class DescribeOrganizationsAccessInput(SdkBaseModel):
    call_as: Optional[CallAsOrStr] = Field(default=UNSET, alias="CallAs")
    """[Service-managed permissions] Specifies whether you are acting as an account administrator in the organization's
    management account or as a delegated administrator in a member account. By default, SELF is specified. If you are
    signed in to the management account, specify SELF. If you are signed in to a delegated administrator account,
    specify DELEGATED_ADMIN. Your Amazon Web Services account must be registered as a delegated administrator in the
    management account. For more information, see Register a delegated administrator in the CloudFormation User
    Guide."""


class DescribeOrganizationsAccessInputDict(TypedDict):
    call_as: NotRequired[CallAsOrStr]
