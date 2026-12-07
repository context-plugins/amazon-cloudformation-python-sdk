from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionRegisterPublisherRequest(SdkBaseModel):
    action: Literal["RegisterPublisher"] = Field(default="RegisterPublisher", alias="Action")
    version: Literal["2010-05-15"] = Field(default="2010-05-15", alias="Version")
    accept_terms_and_conditions: Optional[bool] = Field(default=UNSET, alias="AcceptTermsAndConditions")
    """Whether you accept the Terms and Conditions for publishing extensions in the CloudFormation registry. You must
    accept the terms and conditions in order to register to publish public extensions to the CloudFormation registry.
    The default is false."""

    connection_arn: Optional[str] = Field(default=UNSET, alias="ConnectionArn")
    """If you are using a Bitbucket or GitHub account for identity verification, the Amazon Resource Name (ARN) for your
    connection to that account. For more information, see Prerequisite: Registering your account to publish
    CloudFormation extensions in the CloudFormation Command Line Interface (CLI) User Guide."""


class ActionRegisterPublisherRequestDict(TypedDict):
    action: Literal["RegisterPublisher"]
    version: Literal["2010-05-15"]
    accept_terms_and_conditions: NotRequired[bool]
    connection_arn: NotRequired[str]
