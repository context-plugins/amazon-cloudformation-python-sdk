from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RegisterPublisherOutput(SdkBaseModel):
    publisher_id: Optional[str] = Field(default=UNSET, alias="PublisherId")
    """The ID assigned this account by CloudFormation for publishing extensions."""


class RegisterPublisherOutputDict(TypedDict):
    publisher_id: NotRequired[str]
