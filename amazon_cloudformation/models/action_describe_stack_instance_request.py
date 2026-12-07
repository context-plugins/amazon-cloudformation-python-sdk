from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.call_as_variant_lzhhnh import CallAsVariantLzhhnhOrStr


class ActionDescribeStackInstanceRequest(SdkBaseModel):
    action: Literal["DescribeStackInstance"] = Field(default="DescribeStackInstance", alias="Action")
    version: Literal["2010-05-15"] = Field(default="2010-05-15", alias="Version")
    stack_set_name: str = Field(alias="StackSetName")
    """The name or the unique stack ID of the StackSet that you want to get stack instance information for."""

    stack_instance_account: str = Field(alias="StackInstanceAccount")
    """The ID of an Amazon Web Services account that's associated with this stack instance."""

    stack_instance_region: str = Field(alias="StackInstanceRegion")
    """The name of a Region that's associated with this stack instance."""

    call_as: Optional[CallAsVariantLzhhnhOrStr] = Field(default=UNSET, alias="CallAs")
    """[Service-managed permissions] Specifies whether you are acting as an account administrator in the organization's
    management account or as a delegated administrator in a member account. By default, SELF is specified. Use SELF for
    StackSets with self-managed permissions. If you are signed in to the management account, specify SELF. If you are
    signed in to a delegated administrator account, specify DELEGATED_ADMIN. Your Amazon Web Services account must be
    registered as a delegated administrator in the management account. For more information, see Register a delegated
    administrator in the CloudFor"""


class ActionDescribeStackInstanceRequestDict(TypedDict):
    action: Literal["DescribeStackInstance"]
    version: Literal["2010-05-15"]
    stack_set_name: str
    stack_instance_account: str
    stack_instance_region: str
    call_as: NotRequired[CallAsVariantLzhhnhOrStr]
