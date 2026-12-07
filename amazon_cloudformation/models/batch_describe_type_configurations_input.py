from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .type_configuration_identifier import TypeConfigurationIdentifier, TypeConfigurationIdentifierDict


class BatchDescribeTypeConfigurationsInput(SdkBaseModel):
    type_configuration_identifiers: list[TypeConfigurationIdentifier] = Field(alias="TypeConfigurationIdentifiers")
    """The list of identifiers for the desired extension configurations."""


class BatchDescribeTypeConfigurationsInputDict(TypedDict):
    type_configuration_identifiers: list[TypeConfigurationIdentifierDict]
