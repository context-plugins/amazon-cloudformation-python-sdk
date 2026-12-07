from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .deployment_config import DeploymentConfig, DeploymentConfigDict


class ActionRollbackStackRequest(SdkBaseModel):
    action: Literal["RollbackStack"] = Field(default="RollbackStack", alias="Action")
    version: Literal["2010-05-15"] = Field(default="2010-05-15", alias="Version")
    stack_name: str = Field(alias="StackName")
    """The name that's associated with the stack."""

    role_arn: Optional[str] = Field(default=UNSET, alias="RoleARN")
    """The Amazon Resource Name (ARN) of an IAM role that CloudFormation assumes to rollback the stack."""

    client_request_token: Optional[str] = Field(default=UNSET, alias="ClientRequestToken")
    """A unique identifier for this RollbackStack request."""

    retain_except_on_create: Optional[bool] = Field(default=UNSET, alias="RetainExceptOnCreate")
    """When set to true, newly created resources are deleted when the operation rolls back. This includes newly created
    resources marked with a deletion policy of Retain. Default: false"""

    deployment_config: Optional[DeploymentConfig] = Field(default=UNSET, alias="DeploymentConfig")


class ActionRollbackStackRequestDict(TypedDict):
    action: Literal["RollbackStack"]
    version: Literal["2010-05-15"]
    stack_name: str
    role_arn: NotRequired[str]
    client_request_token: NotRequired[str]
    retain_except_on_create: NotRequired[bool]
    deployment_config: NotRequired[DeploymentConfigDict]
