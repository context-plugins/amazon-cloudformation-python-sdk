from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionDescribePublisherRequest(SdkBaseModel):
    action: Literal["DescribePublisher"] = Field(default="DescribePublisher", alias="Action")
    version: Literal["2010-05-15"] = Field(default="2010-05-15", alias="Version")
    publisher_id: Optional[str] = Field(default=UNSET, alias="PublisherId")
    """The ID of the extension publisher. If you don't supply a PublisherId, and you have registered as an extension
    publisher, DescribePublisher returns information about your own publisher account."""


class ActionDescribePublisherRequestDict(TypedDict):
    action: Literal["DescribePublisher"]
    version: Literal["2010-05-15"]
    publisher_id: NotRequired[str]
