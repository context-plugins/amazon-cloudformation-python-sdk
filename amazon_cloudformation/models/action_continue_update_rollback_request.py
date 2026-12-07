from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionContinueUpdateRollbackRequest(SdkBaseModel):
    action: Literal["ContinueUpdateRollback"] = Field(default="ContinueUpdateRollback", alias="Action")
    version: Literal["2010-05-15"] = Field(default="2010-05-15", alias="Version")
    stack_name: str = Field(alias="StackName")
    """The name or the unique ID of the stack that you want to continue rolling back. Don't specify the name of a nested
    stack (a stack that was created by using the AWS::CloudFormation::Stack resource). Instead, use this operation on
    the parent stack (the stack that contains the AWS::CloudFormation::Stack resource)."""

    role_arn: Optional[str] = Field(default=UNSET, alias="RoleARN")
    """The Amazon Resource Name (ARN) of an IAM role that CloudFormation assumes to roll back the stack. CloudFormation
    uses the role's credentials to make calls on your behalf. CloudFormation always uses this role for all future
    operations on the stack. Provided that users have permission to operate on the stack, CloudFormation uses this role
    even if the users don't have permission to pass it. Ensure that the role grants least permission. If you don't
    specify a value, CloudFormation uses the role that was previously associated with the stack. If no role is
    available, CloudFormation uses a temporary"""

    resources_to_skip: Optional[list[str]] = Field(default=UNSET, alias="ResourcesToSkip")
    """A list of the logical IDs of the resources that CloudFormation skips during the continue update rollback
    operation. You can specify only resources that are in the UPDATE_FAILED state because a rollback failed. You can't
    specify resources that are in the UPDATE_FAILED state for other reasons, for example, because an update was
    canceled. To check why a resource update failed, use the DescribeStackResources action, and view the resource status
    reason. Specify this property to skip rolling back resources that CloudFormation can't successfully roll back. We
    recommend that you troubleshoot resources"""

    client_request_token: Optional[str] = Field(default=UNSET, alias="ClientRequestToken")
    """A unique identifier for this ContinueUpdateRollback request. Specify this token if you plan to retry requests so
    that CloudFormation knows that you're not attempting to continue the rollback to a stack with the same name. You
    might retry ContinueUpdateRollback requests to ensure that CloudFormation successfully received them."""

    force_rollback: Optional[bool] = Field(default=UNSET, alias="ForceRollback")
    """Specifies whether CloudFormation forces the rollback to continue by skipping resources currently in the
    UPDATE_FAILED state. Use this instead of listing each resource individually in ResourcesToSkip. Only resources that
    entered the UPDATE_FAILED state because a rollback failed are skipped. If you don't specify a value, the default is
    false and CloudFormation doesn't skip any resources. ForceRollback and ResourcesToSkip are mutually exclusive.
    Specifying both in the same request returns a validation error. We recommend that you troubleshoot resources before
    skipping them. CloudFormation sets th"""


class ActionContinueUpdateRollbackRequestDict(TypedDict):
    action: Literal["ContinueUpdateRollback"]
    version: Literal["2010-05-15"]
    stack_name: str
    role_arn: NotRequired[str]
    resources_to_skip: NotRequired[list[str]]
    client_request_token: NotRequired[str]
    force_rollback: NotRequired[bool]
