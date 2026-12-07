from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionExecuteChangeSetRequest(SdkBaseModel):
    action: Literal["ExecuteChangeSet"] = Field(default="ExecuteChangeSet", alias="Action")
    version: Literal["2010-05-15"] = Field(default="2010-05-15", alias="Version")
    change_set_name: str = Field(alias="ChangeSetName")
    """The name or Amazon Resource Name (ARN) of the change set that you want use to update the specified stack."""

    stack_name: Optional[str] = Field(default=UNSET, alias="StackName")
    """If you specified the name of a change set, specify the stack name or Amazon Resource Name (ARN) that's associated
    with the change set you want to execute."""

    client_request_token: Optional[str] = Field(default=UNSET, alias="ClientRequestToken")
    """A unique identifier for this ExecuteChangeSet request. Specify this token if you plan to retry requests so that
    CloudFormation knows that you're not attempting to execute a change set to update a stack with the same name. You
    might retry ExecuteChangeSet requests to ensure that CloudFormation successfully received them."""

    disable_rollback: Optional[bool] = Field(default=UNSET, alias="DisableRollback")
    """Preserves the state of previously provisioned resources when an operation fails. This parameter can't be
    specified when the OnStackFailure parameter to the CreateChangeSet API operation was specified. True - if the stack
    creation fails, do nothing. This is equivalent to specifying DO_NOTHING for the OnStackFailure parameter to the
    CreateChangeSet API operation. False - if the stack creation fails, roll back the stack. This is equivalent to
    specifying ROLLBACK for the OnStackFailure parameter to the CreateChangeSet API operation. Default: True"""

    retain_except_on_create: Optional[bool] = Field(default=UNSET, alias="RetainExceptOnCreate")
    """When set to true, newly created resources are deleted when the operation rolls back. This includes newly created
    resources marked with a deletion policy of Retain. Default: false"""


class ActionExecuteChangeSetRequestDict(TypedDict):
    action: Literal["ExecuteChangeSet"]
    version: Literal["2010-05-15"]
    change_set_name: str
    stack_name: NotRequired[str]
    client_request_token: NotRequired[str]
    disable_rollback: NotRequired[bool]
    retain_except_on_create: NotRequired[bool]
