from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AutoDeployment(SdkBaseModel):
    enabled: Optional[bool] = Field(default=UNSET, alias="Enabled")
    """If set to true, StackSets automatically deploys additional stack instances to Organizations accounts that are
    added to a target organization or organizational unit (OU) in the specified Regions. If an account is removed from a
    target organization or OU, StackSets deletes stack instances from the account in the specified Regions."""

    retain_stacks_on_account_removal: Optional[bool] = Field(default=UNSET, alias="RetainStacksOnAccountRemoval")
    """If set to true, stack resources are retained when an account is removed from a target organization or OU. If set
    to false, stack resources are deleted. Specify only if Enabled is set to True."""

    depends_on: Optional[list[str]] = Field(default=UNSET, alias="DependsOn")
    """A list of StackSet ARNs that this StackSet depends on for auto-deployment operations. When auto-deployment is
    triggered, operations will be sequenced to ensure all dependencies complete successfully before this StackSet's
    operation begins."""


class AutoDeploymentDict(TypedDict):
    enabled: NotRequired[bool]
    retain_stacks_on_account_removal: NotRequired[bool]
    depends_on: NotRequired[list[str]]
