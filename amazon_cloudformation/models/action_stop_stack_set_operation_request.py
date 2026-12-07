from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.call_as_variant_pjzfou import CallAsVariantPjzfouOrStr


class ActionStopStackSetOperationRequest(SdkBaseModel):
    action: Literal["StopStackSetOperation"] = Field(default="StopStackSetOperation", alias="Action")
    version: Literal["2010-05-15"] = Field(default="2010-05-15", alias="Version")
    stack_set_name: str = Field(alias="StackSetName")
    """The name or unique ID of the StackSet that you want to stop the operation for."""

    operation_id: str = Field(alias="OperationId")
    """The ID of the stack operation."""

    call_as: Optional[CallAsVariantPjzfouOrStr] = Field(default=UNSET, alias="CallAs")
    """Specifies whether you are acting as an account administrator in the organization's management account or as a
    delegated administrator in a member account. Valid only if the StackSet uses service-managed permissions. By
    default, SELF is specified. Use SELF for StackSets with self-managed permissions. If you are signed in to the
    management account, specify SELF. If you are signed in to a delegated administrator account, specify
    DELEGATED_ADMIN. Your Amazon Web Services account must be registered as a delegated administrator in the management
    account. For more information, see Register a delegate"""


class ActionStopStackSetOperationRequestDict(TypedDict):
    action: Literal["StopStackSetOperation"]
    version: Literal["2010-05-15"]
    stack_set_name: str
    operation_id: str
    call_as: NotRequired[CallAsVariantPjzfouOrStr]
