from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type_variant_zxrhxo import TypeVariantZxrhxoOrStr
from .logging_config import LoggingConfig, LoggingConfigDict


class ActionRegisterTypeRequest(SdkBaseModel):
    action: Literal["RegisterType"] = Field(default="RegisterType", alias="Action")
    version: Literal["2010-05-15"] = Field(default="2010-05-15", alias="Version")
    type_: Optional[TypeVariantZxrhxoOrStr] = Field(default=UNSET, alias="Type")
    """The kind of extension."""

    type_name: str = Field(alias="TypeName")
    """The name of the extension being registered. We suggest that extension names adhere to the following patterns: For
    resource types, company_or_organization::service::type. For modules, company_or_organization::service::type::MODULE.
    For Hooks, MyCompany::Testing::MyTestHook. The following organization namespaces are reserved and can't be used in
    your extension names: Alexa AMZN Amazon AWS Custom Dev"""

    schema_handler_package: str = Field(alias="SchemaHandlerPackage")
    """A URL to the S3 bucket that contains the extension project package that contains the necessary files for the
    extension you want to register. For information about generating a schema handler package for the extension you want
    to register, see submit in the CloudFormation Command Line Interface (CLI) User Guide. The user registering the
    extension must be able to access the package in the S3 bucket. That's, the user needs to have GetObject permissions
    for the schema handler package. For more information, see Actions, Resources, and Condition Keys for Amazon S3 in
    the Identity and Access Manageme"""

    logging_config: Optional[LoggingConfig] = Field(default=UNSET, alias="LoggingConfig")
    execution_role_arn: Optional[str] = Field(default=UNSET, alias="ExecutionRoleArn")
    """The Amazon Resource Name (ARN) of the IAM role for CloudFormation to assume when invoking the extension. For
    CloudFormation to assume the specified execution role, the role must contain a trust relationship with the
    CloudFormation service principal (resources.cloudformation.amazonaws.com). For more information about adding trust
    relationships, see Modifying a role trust policy in the Identity and Access Management User Guide. If your extension
    calls Amazon Web Services APIs in any of its handlers, you must create an IAM execution role that includes the
    necessary permissions to call those Amazo"""

    client_request_token: Optional[str] = Field(default=UNSET, alias="ClientRequestToken")
    """A unique identifier that acts as an idempotency key for this registration request. Specifying a client request
    token prevents CloudFormation from generating more than one version of an extension from the same registration
    request, even if the request is submitted multiple times."""


class ActionRegisterTypeRequestDict(TypedDict):
    action: Literal["RegisterType"]
    version: Literal["2010-05-15"]
    type_: NotRequired[TypeVariantZxrhxoOrStr]
    type_name: str
    schema_handler_package: str
    logging_config: NotRequired[LoggingConfigDict]
    execution_role_arn: NotRequired[str]
    client_request_token: NotRequired[str]
