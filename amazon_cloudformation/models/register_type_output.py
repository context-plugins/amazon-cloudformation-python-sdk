from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RegisterTypeOutput(SdkBaseModel):
    registration_token: Optional[str] = Field(default=UNSET, alias="RegistrationToken")
    """The identifier for this registration request. Use this registration token when calling DescribeTypeRegistration,
    which returns information about the status and IDs of the extension registration."""


class RegisterTypeOutputDict(TypedDict):
    registration_token: NotRequired[str]
