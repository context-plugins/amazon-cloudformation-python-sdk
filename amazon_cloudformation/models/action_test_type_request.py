from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type_variant_sjqdns import TypeVariantSjqdnsOrStr


class ActionTestTypeRequest(SdkBaseModel):
    action: Literal["TestType"] = Field(default="TestType", alias="Action")
    version: Literal["2010-05-15"] = Field(default="2010-05-15", alias="Version")
    arn: Optional[str] = Field(default=UNSET, alias="Arn")
    """The Amazon Resource Name (ARN) of the extension. Conditional: You must specify Arn, or TypeName and Type."""

    type_: Optional[TypeVariantSjqdnsOrStr] = Field(default=UNSET, alias="Type")
    """The type of the extension to test. Conditional: You must specify Arn, or TypeName and Type."""

    type_name: Optional[str] = Field(default=UNSET, alias="TypeName")
    """The name of the extension to test. Conditional: You must specify Arn, or TypeName and Type."""

    version_id: Optional[str] = Field(default=UNSET, alias="VersionId")
    """The version of the extension to test. You can specify the version id with either Arn, or with TypeName and Type.
    If you don't specify a version, CloudFormation uses the default version of the extension in this account and Region
    for testing."""

    log_delivery_bucket: Optional[str] = Field(default=UNSET, alias="LogDeliveryBucket")
    """The S3 bucket to which CloudFormation delivers the contract test execution logs. CloudFormation delivers the logs
    by the time contract testing has completed and the extension has been assigned a test type status of PASSED or
    FAILED. The user calling TestType must be able to access items in the specified S3 bucket. Specifically, the user
    needs the following permissions: GetObject PutObject For more information, see Actions, Resources, and Condition
    Keys for Amazon S3 in the Identity and Access Management User Guide."""


class ActionTestTypeRequestDict(TypedDict):
    action: Literal["TestType"]
    version: Literal["2010-05-15"]
    arn: NotRequired[str]
    type_: NotRequired[TypeVariantSjqdnsOrStr]
    type_name: NotRequired[str]
    version_id: NotRequired[str]
    log_delivery_bucket: NotRequired[str]
