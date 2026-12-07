from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SetTypeConfigurationOutput(SdkBaseModel):
    configuration_arn: Optional[str] = Field(default=UNSET, alias="ConfigurationArn")
    """The Amazon Resource Name (ARN) for the configuration data in this account and Region. Conditional: You must
    specify ConfigurationArn, or Type and TypeName."""


class SetTypeConfigurationOutputDict(TypedDict):
    configuration_arn: NotRequired[str]
