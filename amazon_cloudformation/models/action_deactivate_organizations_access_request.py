from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ActionDeactivateOrganizationsAccessRequest(SdkBaseModel):
    action: Literal["DeactivateOrganizationsAccess"] = Field(default="DeactivateOrganizationsAccess", alias="Action")
    version: Literal["2010-05-15"] = Field(default="2010-05-15", alias="Version")


class ActionDeactivateOrganizationsAccessRequestDict(TypedDict):
    action: Literal["DeactivateOrganizationsAccess"]
    version: Literal["2010-05-15"]
