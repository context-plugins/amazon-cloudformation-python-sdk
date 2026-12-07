from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ActionDescribeResourceScanRequest(SdkBaseModel):
    action: Literal["DescribeResourceScan"] = Field(default="DescribeResourceScan", alias="Action")
    version: Literal["2010-05-15"] = Field(default="2010-05-15", alias="Version")
    resource_scan_id: str = Field(alias="ResourceScanId")
    """The Amazon Resource Name (ARN) of the resource scan."""


class ActionDescribeResourceScanRequestDict(TypedDict):
    action: Literal["DescribeResourceScan"]
    version: Literal["2010-05-15"]
    resource_scan_id: str
