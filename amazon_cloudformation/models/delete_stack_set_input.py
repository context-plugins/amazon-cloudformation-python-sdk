from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.call_as_variant_lzhhnh import CallAsVariantLzhhnhOrStr


class DeleteStackSetInput(SdkBaseModel):
    stack_set_name: str = Field(alias="StackSetName")
    """The name or unique ID of the StackSet that you're deleting. You can obtain this value by running
    ListStackSets."""

    call_as: Optional[CallAsVariantLzhhnhOrStr] = Field(default=UNSET, alias="CallAs")
    """[Service-managed permissions] Specifies whether you are acting as an account administrator in the organization's
    management account or as a delegated administrator in a member account. By default, SELF is specified. Use SELF for
    StackSets with self-managed permissions. If you are signed in to the management account, specify SELF. If you are
    signed in to a delegated administrator account, specify DELEGATED_ADMIN. Your Amazon Web Services account must be
    registered as a delegated administrator in the management account. For more information, see Register a delegated
    administrator in the CloudFor"""


class DeleteStackSetInputDict(TypedDict):
    stack_set_name: str
    call_as: NotRequired[CallAsVariantLzhhnhOrStr]
