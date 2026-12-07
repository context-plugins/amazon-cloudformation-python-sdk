from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.identity_provider import IdentityProviderOrStr
from .enums.publisher_status import PublisherStatusOrStr


class DescribePublisherOutput(SdkBaseModel):
    publisher_id: Optional[str] = Field(default=UNSET, alias="PublisherId")
    """The ID of the extension publisher."""

    publisher_status: Optional[PublisherStatusOrStr] = Field(default=UNSET, alias="PublisherStatus")
    """Whether the publisher is verified. Currently, all registered publishers are verified."""

    identity_provider: Optional[IdentityProviderOrStr] = Field(default=UNSET, alias="IdentityProvider")
    """The type of account used as the identity provider when registering this publisher with CloudFormation."""

    publisher_profile: Optional[str] = Field(default=UNSET, alias="PublisherProfile")
    """The URL to the publisher's profile with the identity provider."""


class DescribePublisherOutputDict(TypedDict):
    publisher_id: NotRequired[str]
    publisher_status: NotRequired[PublisherStatusOrStr]
    identity_provider: NotRequired[IdentityProviderOrStr]
    publisher_profile: NotRequired[str]
