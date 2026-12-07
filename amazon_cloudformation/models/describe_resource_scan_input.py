from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DescribeResourceScanInput(SdkBaseModel):
    resource_scan_id: str = Field(alias="ResourceScanId")
    """The Amazon Resource Name (ARN) of the resource scan."""


class DescribeResourceScanInputDict(TypedDict):
    resource_scan_id: str
