from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_hookcompletesucceeded import StatusHookcompletesucceededOrStr
from .enums.target_type_changeset import TargetTypeChangesetOrStr


class ActionListHookResultsRequest(SdkBaseModel):
    action: Literal["ListHookResults"] = Field(default="ListHookResults", alias="Action")
    version: Literal["2010-05-15"] = Field(default="2010-05-15", alias="Version")
    target_type: Optional[TargetTypeChangesetOrStr] = Field(default=UNSET, alias="TargetType")
    """Filters results by target type. Currently, only CHANGE_SET and CLOUD_CONTROL are supported filter options.
    Required when TargetId is specified and cannot be used otherwise."""

    target_id: Optional[str] = Field(default=UNSET, alias="TargetId")
    """Filters results by the unique identifier of the target the Hook was invoked against. For change sets, this is the
    change set ARN. When the target is a Cloud Control API operation, this value must be the HookRequestToken returned
    by the Cloud Control API request. For more information on the HookRequestToken, see ProgressEvent. Required when
    TargetType is specified and cannot be used otherwise."""

    type_arn: Optional[str] = Field(default=UNSET, alias="TypeArn")
    """Filters results by the ARN of the Hook. Can be used alone or in combination with Status."""

    status: Optional[StatusHookcompletesucceededOrStr] = Field(default=UNSET, alias="Status")
    """Filters results by the status of Hook invocations. Can only be used in combination with TypeArn. Valid values
    are: HOOK_IN_PROGRESS: The Hook is currently running. HOOK_COMPLETE_SUCCEEDED: The Hook completed successfully.
    HOOK_COMPLETE_FAILED: The Hook completed but failed validation. HOOK_FAILED: The Hook encountered an error during
    execution."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token for the next set of items to return. (You received this token from a previous call.)"""


class ActionListHookResultsRequestDict(TypedDict):
    action: Literal["ListHookResults"]
    version: Literal["2010-05-15"]
    target_type: NotRequired[TargetTypeChangesetOrStr]
    target_id: NotRequired[str]
    type_arn: NotRequired[str]
    status: NotRequired[StatusHookcompletesucceededOrStr]
    next_token: NotRequired[str]
