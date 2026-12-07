from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .type_configuration_identifier import TypeConfigurationIdentifier, TypeConfigurationIdentifierDict


class ActionBatchDescribeTypeConfigurationsRequest(SdkBaseModel):
    action: Literal["BatchDescribeTypeConfigurations"] = Field(
        default="BatchDescribeTypeConfigurations", alias="Action"
    )
    version: Literal["2010-05-15"] = Field(default="2010-05-15", alias="Version")
    type_configuration_identifiers: list[TypeConfigurationIdentifier] = Field(alias="TypeConfigurationIdentifiers")
    """The list of identifiers for the desired extension configurations."""


class ActionBatchDescribeTypeConfigurationsRequestDict(TypedDict):
    action: Literal["BatchDescribeTypeConfigurations"]
    version: Literal["2010-05-15"]
    type_configuration_identifiers: list[TypeConfigurationIdentifierDict]
