from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .deployment_targets import DeploymentTargets, DeploymentTargetsDict
from .enums.call_as_variant_lzhhnh import CallAsVariantLzhhnhOrStr
from .stack_set_operation_preferences import StackSetOperationPreferences, StackSetOperationPreferencesDict


class ActionDeleteStackInstancesRequest(SdkBaseModel):
    action: Literal["DeleteStackInstances"] = Field(default="DeleteStackInstances", alias="Action")
    version: Literal["2010-05-15"] = Field(default="2010-05-15", alias="Version")
    stack_set_name: str = Field(alias="StackSetName")
    """The name or unique ID of the StackSet that you want to delete stack instances for."""

    accounts: Optional[list[str]] = Field(default=UNSET, alias="Accounts")
    """[Self-managed permissions] The account IDs of the Amazon Web Services accounts that you want to delete stack
    instances for. You can specify Accounts or DeploymentTargets, but not both."""

    deployment_targets: Optional[DeploymentTargets] = Field(default=UNSET, alias="DeploymentTargets")
    regions: list[str] = Field(alias="Regions")
    """The Amazon Web Services Regions where you want to delete StackSet instances."""

    operation_preferences: Optional[StackSetOperationPreferences] = Field(default=UNSET, alias="OperationPreferences")
    retain_stacks: bool = Field(alias="RetainStacks")
    """Removes the stack instances from the specified StackSet, but doesn't delete the stacks. You can't reassociate a
    retained stack or add an existing, saved stack to a new stack set. For more information, see StackSet operation
    options."""

    operation_id: Optional[str] = Field(default=UNSET, alias="OperationId")
    """The unique identifier for this StackSet operation. If you don't specify an operation ID, the SDK generates one
    automatically. The operation ID also functions as an idempotency token, to ensure that CloudFormation performs the
    StackSet operation only once, even if you retry the request multiple times. You can retry StackSet operation
    requests to ensure that CloudFormation successfully received them. Repeating this StackSet operation with a new
    operation ID retries all stack instances whose status is OUTDATED."""

    call_as: Optional[CallAsVariantLzhhnhOrStr] = Field(default=UNSET, alias="CallAs")
    """[Service-managed permissions] Specifies whether you are acting as an account administrator in the organization's
    management account or as a delegated administrator in a member account. By default, SELF is specified. Use SELF for
    StackSets with self-managed permissions. If you are signed in to the management account, specify SELF. If you are
    signed in to a delegated administrator account, specify DELEGATED_ADMIN. Your Amazon Web Services account must be
    registered as a delegated administrator in the management account. For more information, see Register a delegated
    administrator in the CloudFor"""


class ActionDeleteStackInstancesRequestDict(TypedDict):
    action: Literal["DeleteStackInstances"]
    version: Literal["2010-05-15"]
    stack_set_name: str
    accounts: NotRequired[list[str]]
    deployment_targets: NotRequired[DeploymentTargetsDict]
    regions: list[str]
    operation_preferences: NotRequired[StackSetOperationPreferencesDict]
    retain_stacks: bool
    operation_id: NotRequired[str]
    call_as: NotRequired[CallAsVariantLzhhnhOrStr]
