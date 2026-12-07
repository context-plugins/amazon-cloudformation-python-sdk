from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.deprecated_status import DeprecatedStatusOrStr
from .enums.type_variant_npjami import TypeVariantNpjamiOrStr


class ActionListTypeVersionsRequest(SdkBaseModel):
    action: Literal["ListTypeVersions"] = Field(default="ListTypeVersions", alias="Action")
    version: Literal["2010-05-15"] = Field(default="2010-05-15", alias="Version")
    type_: Optional[TypeVariantNpjamiOrStr] = Field(default=UNSET, alias="Type")
    """The kind of the extension. Conditional: You must specify either TypeName and Type, or Arn."""

    type_name: Optional[str] = Field(default=UNSET, alias="TypeName")
    """The name of the extension for which you want version summary information. Conditional: You must specify either
    TypeName and Type, or Arn."""

    arn: Optional[str] = Field(default=UNSET, alias="Arn")
    """The Amazon Resource Name (ARN) of the extension for which you want version summary information. Conditional: You
    must specify either TypeName and Type, or Arn."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of results to be returned with a single call. If the number of available results exceeds this
    maximum, the response includes a NextToken value that you can assign to the NextToken request parameter to get the
    next set of results."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token for the next set of items to return. (You received this token from a previous call.)"""

    deprecated_status: Optional[DeprecatedStatusOrStr] = Field(default=UNSET, alias="DeprecatedStatus")
    """The deprecation status of the extension versions that you want to get summary information about. Valid values
    include: LIVE: The extension version is registered and can be used in CloudFormation operations, dependent on its
    provisioning behavior and visibility scope. DEPRECATED: The extension version has been deregistered and can no
    longer be used in CloudFormation operations. The default is LIVE."""

    publisher_id: Optional[str] = Field(default=UNSET, alias="PublisherId")
    """The publisher ID of the extension publisher. Extensions published by Amazon aren't assigned a publisher ID."""


class ActionListTypeVersionsRequestDict(TypedDict):
    action: Literal["ListTypeVersions"]
    version: Literal["2010-05-15"]
    type_: NotRequired[TypeVariantNpjamiOrStr]
    type_name: NotRequired[str]
    arn: NotRequired[str]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
    deprecated_status: NotRequired[DeprecatedStatusOrStr]
    publisher_id: NotRequired[str]
