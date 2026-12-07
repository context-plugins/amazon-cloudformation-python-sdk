from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class TestTypeOutput(SdkBaseModel):
    type_version_arn: Optional[str] = Field(default=UNSET, alias="TypeVersionArn")
    """The Amazon Resource Name (ARN) of the extension."""


class TestTypeOutputDict(TypedDict):
    type_version_arn: NotRequired[str]
