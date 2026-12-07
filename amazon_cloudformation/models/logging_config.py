from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class LoggingConfig(SdkBaseModel):
    log_role_arn: str = Field(alias="LogRoleArn")
    """The Amazon Resource Name (ARN) of the role that CloudFormation should assume when sending log entries to
    CloudWatch Logs."""

    log_group_name: str = Field(alias="LogGroupName")
    """The Amazon CloudWatch Logs group to which CloudFormation sends error logging information when invoking the
    extension's handlers."""


class LoggingConfigDict(TypedDict):
    log_role_arn: str
    log_group_name: str
