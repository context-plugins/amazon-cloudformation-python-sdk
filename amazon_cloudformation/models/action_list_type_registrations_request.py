from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.registration_status_filter import RegistrationStatusFilterOrStr
from .enums.type_variant_hqnqrw import TypeVariantHqnqrwOrStr


class ActionListTypeRegistrationsRequest(SdkBaseModel):
    action: Literal["ListTypeRegistrations"] = Field(default="ListTypeRegistrations", alias="Action")
    version: Literal["2010-05-15"] = Field(default="2010-05-15", alias="Version")
    type_: Optional[TypeVariantHqnqrwOrStr] = Field(default=UNSET, alias="Type")
    """The kind of extension. Conditional: You must specify either TypeName and Type, or Arn."""

    type_name: Optional[str] = Field(default=UNSET, alias="TypeName")
    """The name of the extension. Conditional: You must specify either TypeName and Type, or Arn."""

    type_arn: Optional[str] = Field(default=UNSET, alias="TypeArn")
    """The Amazon Resource Name (ARN) of the extension. Conditional: You must specify either TypeName and Type, or
    Arn."""

    registration_status_filter: Optional[RegistrationStatusFilterOrStr] = Field(
        default=UNSET, alias="RegistrationStatusFilter"
    )
    """The current status of the extension registration request. The default is IN_PROGRESS."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of results to be returned with a single call. If the number of available results exceeds this
    maximum, the response includes a NextToken value that you can assign to the NextToken request parameter to get the
    next set of results."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token for the next set of items to return. (You received this token from a previous call.)"""


class ActionListTypeRegistrationsRequestDict(TypedDict):
    action: Literal["ListTypeRegistrations"]
    version: Literal["2010-05-15"]
    type_: NotRequired[TypeVariantHqnqrwOrStr]
    type_name: NotRequired[str]
    type_arn: NotRequired[str]
    registration_status_filter: NotRequired[RegistrationStatusFilterOrStr]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
