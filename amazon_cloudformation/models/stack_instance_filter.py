from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.name_aws_cloud_formation_stack_instance_api import NameAwsCloudFormationStackInstanceApiOrStr


class StackInstanceFilter(SdkBaseModel):
    name: Optional[NameAwsCloudFormationStackInstanceApiOrStr] = Field(default=UNSET, alias="Name")
    """The type of filter to apply."""

    values: Optional[str] = Field(default=UNSET, alias="Values")
    """The status to filter by."""


class StackInstanceFilterDict(TypedDict):
    name: NotRequired[NameAwsCloudFormationStackInstanceApiOrStr]
    values: NotRequired[str]
