from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ActionActivateOrganizationsAccessRequest(SdkBaseModel):
    action: Literal["ActivateOrganizationsAccess"] = Field(default="ActivateOrganizationsAccess", alias="Action")
    version: Literal["2010-05-15"] = Field(default="2010-05-15", alias="Version")


class ActionActivateOrganizationsAccessRequestDict(TypedDict):
    action: Literal["ActivateOrganizationsAccess"]
    version: Literal["2010-05-15"]
