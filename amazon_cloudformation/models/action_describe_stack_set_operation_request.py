from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.call_as_variant_lzhhnh import CallAsVariantLzhhnhOrStr


class ActionDescribeStackSetOperationRequest(SdkBaseModel):
    action: Literal["DescribeStackSetOperation"] = Field(default="DescribeStackSetOperation", alias="Action")
    version: Literal["2010-05-15"] = Field(default="2010-05-15", alias="Version")
    stack_set_name: str = Field(alias="StackSetName")
    """The name or the unique stack ID of the StackSet for the stack operation."""

    operation_id: str = Field(alias="OperationId")
    """The unique ID of the StackSet operation."""

    call_as: Optional[CallAsVariantLzhhnhOrStr] = Field(default=UNSET, alias="CallAs")
    """[Service-managed permissions] Specifies whether you are acting as an account administrator in the organization's
    management account or as a delegated administrator in a member account. By default, SELF is specified. Use SELF for
    StackSets with self-managed permissions. If you are signed in to the management account, specify SELF. If you are
    signed in to a delegated administrator account, specify DELEGATED_ADMIN. Your Amazon Web Services account must be
    registered as a delegated administrator in the management account. For more information, see Register a delegated
    administrator in the CloudFor"""


class ActionDescribeStackSetOperationRequestDict(TypedDict):
    action: Literal["DescribeStackSetOperation"]
    version: Literal["2010-05-15"]
    stack_set_name: str
    operation_id: str
    call_as: NotRequired[CallAsVariantLzhhnhOrStr]
