from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PublishTypeOutput(SdkBaseModel):
    public_type_arn: Optional[str] = Field(default=UNSET, alias="PublicTypeArn")
    """The Amazon Resource Name (ARN) assigned to the public extension upon publication."""


class PublishTypeOutputDict(TypedDict):
    public_type_arn: NotRequired[str]
