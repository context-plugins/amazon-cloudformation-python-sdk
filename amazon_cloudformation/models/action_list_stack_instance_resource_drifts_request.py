from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.call_as_variant_lzhhnh import CallAsVariantLzhhnhOrStr
from .enums.stack_instance_resource_drift_status import StackInstanceResourceDriftStatusOrStr


class ActionListStackInstanceResourceDriftsRequest(SdkBaseModel):
    action: Literal["ListStackInstanceResourceDrifts"] = Field(
        default="ListStackInstanceResourceDrifts", alias="Action"
    )
    version: Literal["2010-05-15"] = Field(default="2010-05-15", alias="Version")
    stack_set_name: str = Field(alias="StackSetName")
    """The name or unique ID of the StackSet that you want to list drifted resources for."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token for the next set of items to return. (You received this token from a previous call.)"""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of results to be returned with a single call. If the number of available results exceeds this
    maximum, the response includes a NextToken value that you can assign to the NextToken request parameter to get the
    next set of results."""

    stack_instance_resource_drift_statuses: Optional[list[StackInstanceResourceDriftStatusOrStr]] = Field(
        default=UNSET, alias="StackInstanceResourceDriftStatuses"
    )
    """The resource drift status of the stack instance. DELETED: The resource differs from its expected template
    configuration in that the resource has been deleted. MODIFIED: One or more resource properties differ from their
    expected template values. IN_SYNC: The resource's actual configuration matches its expected template configuration.
    NOT_CHECKED: CloudFormation doesn't currently return this value."""

    stack_instance_account: str = Field(alias="StackInstanceAccount")
    """The name of the Amazon Web Services account that you want to list resource drifts for."""

    stack_instance_region: str = Field(alias="StackInstanceRegion")
    """The name of the Region where you want to list resource drifts."""

    operation_id: str = Field(alias="OperationId")
    """The unique ID of the drift operation."""

    call_as: Optional[CallAsVariantLzhhnhOrStr] = Field(default=UNSET, alias="CallAs")
    """[Service-managed permissions] Specifies whether you are acting as an account administrator in the organization's
    management account or as a delegated administrator in a member account. By default, SELF is specified. Use SELF for
    StackSets with self-managed permissions. If you are signed in to the management account, specify SELF. If you are
    signed in to a delegated administrator account, specify DELEGATED_ADMIN. Your Amazon Web Services account must be
    registered as a delegated administrator in the management account. For more information, see Register a delegated
    administrator in the CloudFor"""


class ActionListStackInstanceResourceDriftsRequestDict(TypedDict):
    action: Literal["ListStackInstanceResourceDrifts"]
    version: Literal["2010-05-15"]
    stack_set_name: str
    next_token: NotRequired[str]
    max_results: NotRequired[int]
    stack_instance_resource_drift_statuses: NotRequired[list[StackInstanceResourceDriftStatusOrStr]]
    stack_instance_account: str
    stack_instance_region: str
    operation_id: str
    call_as: NotRequired[CallAsVariantLzhhnhOrStr]
