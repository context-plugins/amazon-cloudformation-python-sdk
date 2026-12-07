from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .type_configuration_identifier import TypeConfigurationIdentifier, TypeConfigurationIdentifierDict


class BatchDescribeTypeConfigurationsError(SdkBaseModel):
    error_code: Optional[str] = Field(default=UNSET, alias="ErrorCode")
    """The error code."""

    error_message: Optional[str] = Field(default=UNSET, alias="ErrorMessage")
    """The error message."""

    type_configuration_identifier: Optional[TypeConfigurationIdentifier] = Field(
        default=UNSET, alias="TypeConfigurationIdentifier"
    )


class BatchDescribeTypeConfigurationsErrorDict(TypedDict):
    error_code: NotRequired[str]
    error_message: NotRequired[str]
    type_configuration_identifier: NotRequired[TypeConfigurationIdentifierDict]
