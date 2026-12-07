from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class StartResourceScanOutput(SdkBaseModel):
    resource_scan_id: Optional[str] = Field(default=UNSET, alias="ResourceScanId")
    """The Amazon Resource Name (ARN) of the resource scan. The format is
    arn:${Partition}:cloudformation:${Region}:${Account}:resourceScan/${Id}. An example is
    arn:aws:cloudformation:us-east-1:123456789012:resourceScan/f5b490f7-7ed4-428a-aa06-31ff25db0772 ."""


class StartResourceScanOutputDict(TypedDict):
    resource_scan_id: NotRequired[str]
