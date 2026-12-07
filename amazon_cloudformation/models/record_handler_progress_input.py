from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.current_operation_status import CurrentOperationStatusOrStr
from .enums.error_code import ErrorCodeOrStr
from .enums.operation_status_pending import OperationStatusPendingOrStr


class RecordHandlerProgressInput(SdkBaseModel):
    bearer_token: str = Field(alias="BearerToken")
    """Reserved for use by the CloudFormation CLI."""

    operation_status: OperationStatusPendingOrStr = Field(alias="OperationStatus")
    """Reserved for use by the CloudFormation CLI."""

    current_operation_status: Optional[CurrentOperationStatusOrStr] = Field(
        default=UNSET, alias="CurrentOperationStatus"
    )
    """Reserved for use by the CloudFormation CLI."""

    status_message: Optional[str] = Field(default=UNSET, alias="StatusMessage")
    """Reserved for use by the CloudFormation CLI."""

    error_code: Optional[ErrorCodeOrStr] = Field(default=UNSET, alias="ErrorCode")
    """Reserved for use by the CloudFormation CLI."""

    resource_model: Optional[str] = Field(default=UNSET, alias="ResourceModel")
    """Reserved for use by the CloudFormation CLI."""

    client_request_token: Optional[str] = Field(default=UNSET, alias="ClientRequestToken")
    """Reserved for use by the CloudFormation CLI."""


class RecordHandlerProgressInputDict(TypedDict):
    bearer_token: str
    operation_status: OperationStatusPendingOrStr
    current_operation_status: NotRequired[CurrentOperationStatusOrStr]
    status_message: NotRequired[str]
    error_code: NotRequired[ErrorCodeOrStr]
    resource_model: NotRequired[str]
    client_request_token: NotRequired[str]
