from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .batch_describe_type_configurations_error import (
    BatchDescribeTypeConfigurationsError,
    BatchDescribeTypeConfigurationsErrorDict,
)
from .type_configuration_details import TypeConfigurationDetails, TypeConfigurationDetailsDict
from .type_configuration_identifier import TypeConfigurationIdentifier, TypeConfigurationIdentifierDict


class BatchDescribeTypeConfigurationsOutput(SdkBaseModel):
    errors: Optional[list[BatchDescribeTypeConfigurationsError]] = Field(default=UNSET, alias="Errors")
    """A list of information concerning any errors generated during the setting of the specified configurations."""

    unprocessed_type_configurations: Optional[list[TypeConfigurationIdentifier]] = Field(
        default=UNSET, alias="UnprocessedTypeConfigurations"
    )
    """A list of any of the specified extension configurations that CloudFormation could not process for any reason."""

    type_configurations: Optional[list[TypeConfigurationDetails]] = Field(default=UNSET, alias="TypeConfigurations")
    """A list of any of the specified extension configurations from the CloudFormation registry."""


class BatchDescribeTypeConfigurationsOutputDict(TypedDict):
    errors: NotRequired[list[BatchDescribeTypeConfigurationsErrorDict]]
    unprocessed_type_configurations: NotRequired[list[TypeConfigurationIdentifierDict]]
    type_configurations: NotRequired[list[TypeConfigurationDetailsDict]]
