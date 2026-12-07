from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .deployment_targets import DeploymentTargets, DeploymentTargetsDict
from .enums.call_as_variant_lzhhnh import CallAsVariantLzhhnhOrStr
from .parameter import Parameter, ParameterDict
from .stack_set_operation_preferences import StackSetOperationPreferences, StackSetOperationPreferencesDict


class ActionUpdateStackInstancesRequest(SdkBaseModel):
    action: Literal["UpdateStackInstances"] = Field(default="UpdateStackInstances", alias="Action")
    version: Literal["2010-05-15"] = Field(default="2010-05-15", alias="Version")
    stack_set_name: str = Field(alias="StackSetName")
    """The name or unique ID of the StackSet associated with the stack instances."""

    accounts: Optional[list[str]] = Field(default=UNSET, alias="Accounts")
    """[Self-managed permissions] The account IDs of one or more Amazon Web Services accounts in which you want to
    update parameter values for stack instances. The overridden parameter values will be applied to all stack instances
    in the specified accounts and Amazon Web Services Regions. You can specify Accounts or DeploymentTargets, but not
    both."""

    deployment_targets: Optional[DeploymentTargets] = Field(default=UNSET, alias="DeploymentTargets")
    regions: list[str] = Field(alias="Regions")
    """The names of one or more Amazon Web Services Regions in which you want to update parameter values for stack
    instances. The overridden parameter values will be applied to all stack instances in the specified accounts and
    Amazon Web Services Regions."""

    parameter_overrides: Optional[list[Parameter]] = Field(default=UNSET, alias="ParameterOverrides")
    """A list of input parameters whose values you want to update for the specified stack instances. Any overridden
    parameter values will be applied to all stack instances in the specified accounts and Amazon Web Services Regions.
    When specifying parameters and their values, be aware of how CloudFormation sets parameter values during stack
    instance update operations: To override the current value for a parameter, include the parameter and specify its
    value. To leave an overridden parameter set to its present value, include the parameter and specify UsePreviousValue
    as true. (You can't specify both a"""

    operation_preferences: Optional[StackSetOperationPreferences] = Field(default=UNSET, alias="OperationPreferences")
    operation_id: Optional[str] = Field(default=UNSET, alias="OperationId")
    """The unique identifier for this StackSet operation. The operation ID also functions as an idempotency token, to
    ensure that CloudFormation performs the StackSet operation only once, even if you retry the request multiple times.
    You might retry StackSet operation requests to ensure that CloudFormation successfully received them. If you don't
    specify an operation ID, the SDK generates one automatically."""

    call_as: Optional[CallAsVariantLzhhnhOrStr] = Field(default=UNSET, alias="CallAs")
    """[Service-managed permissions] Specifies whether you are acting as an account administrator in the organization's
    management account or as a delegated administrator in a member account. By default, SELF is specified. Use SELF for
    StackSets with self-managed permissions. If you are signed in to the management account, specify SELF. If you are
    signed in to a delegated administrator account, specify DELEGATED_ADMIN. Your Amazon Web Services account must be
    registered as a delegated administrator in the management account. For more information, see Register a delegated
    administrator in the CloudFor"""


class ActionUpdateStackInstancesRequestDict(TypedDict):
    action: Literal["UpdateStackInstances"]
    version: Literal["2010-05-15"]
    stack_set_name: str
    accounts: NotRequired[list[str]]
    deployment_targets: NotRequired[DeploymentTargetsDict]
    regions: list[str]
    parameter_overrides: NotRequired[list[ParameterDict]]
    operation_preferences: NotRequired[StackSetOperationPreferencesDict]
    operation_id: NotRequired[str]
    call_as: NotRequired[CallAsVariantLzhhnhOrStr]
