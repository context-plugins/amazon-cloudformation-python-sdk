from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.progress_status import ProgressStatusOrStr


class DescribeTypeRegistrationOutput(SdkBaseModel):
    progress_status: Optional[ProgressStatusOrStr] = Field(default=UNSET, alias="ProgressStatus")
    """The current status of the extension registration request."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description of the extension registration request."""

    type_arn: Optional[str] = Field(default=UNSET, alias="TypeArn")
    """The Amazon Resource Name (ARN) of the extension being registered. For registration requests with a ProgressStatus
    of other than COMPLETE, this will be null."""

    type_version_arn: Optional[str] = Field(default=UNSET, alias="TypeVersionArn")
    """The Amazon Resource Name (ARN) of this specific version of the extension being registered. For registration
    requests with a ProgressStatus of other than COMPLETE, this will be null."""


class DescribeTypeRegistrationOutputDict(TypedDict):
    progress_status: NotRequired[ProgressStatusOrStr]
    description: NotRequired[str]
    type_arn: NotRequired[str]
    type_version_arn: NotRequired[str]
