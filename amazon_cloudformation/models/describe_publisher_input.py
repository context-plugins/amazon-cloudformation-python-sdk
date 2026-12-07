from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DescribePublisherInput(SdkBaseModel):
    publisher_id: Optional[str] = Field(default=UNSET, alias="PublisherId")
    """The ID of the extension publisher. If you don't supply a PublisherId, and you have registered as an extension
    publisher, DescribePublisher returns information about your own publisher account."""


class DescribePublisherInputDict(TypedDict):
    publisher_id: NotRequired[str]
