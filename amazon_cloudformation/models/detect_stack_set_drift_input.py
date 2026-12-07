from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.call_as_variant_lzhhnh import CallAsVariantLzhhnhOrStr
from .stack_set_operation_preferences import StackSetOperationPreferences, StackSetOperationPreferencesDict


class DetectStackSetDriftInput(SdkBaseModel):
    stack_set_name: str = Field(alias="StackSetName")
    """The name of the StackSet on which to perform the drift detection operation."""

    operation_preferences: Optional[StackSetOperationPreferences] = Field(default=UNSET, alias="OperationPreferences")
    operation_id: Optional[str] = Field(default=UNSET, alias="OperationId")
    """The ID of the StackSet operation."""

    call_as: Optional[CallAsVariantLzhhnhOrStr] = Field(default=UNSET, alias="CallAs")
    """[Service-managed permissions] Specifies whether you are acting as an account administrator in the organization's
    management account or as a delegated administrator in a member account. By default, SELF is specified. Use SELF for
    StackSets with self-managed permissions. If you are signed in to the management account, specify SELF. If you are
    signed in to a delegated administrator account, specify DELEGATED_ADMIN. Your Amazon Web Services account must be
    registered as a delegated administrator in the management account. For more information, see Register a delegated
    administrator in the CloudFor"""


class DetectStackSetDriftInputDict(TypedDict):
    stack_set_name: str
    operation_preferences: NotRequired[StackSetOperationPreferencesDict]
    operation_id: NotRequired[str]
    call_as: NotRequired[CallAsVariantLzhhnhOrStr]
