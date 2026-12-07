from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.deprecated_status_variant_isolua import DeprecatedStatusVariantIsoluaOrStr
from .enums.provisioning_type_variant_kjntbb import ProvisioningTypeVariantKjntbbOrStr
from .enums.type_variant_fvirgl import TypeVariantFvirglOrStr
from .enums.visibility_variant_ybdiho import VisibilityVariantYbdihoOrStr
from .type_filters import TypeFilters, TypeFiltersDict


class ActionListTypesRequest(SdkBaseModel):
    action: Literal["ListTypes"] = Field(default="ListTypes", alias="Action")
    version: Literal["2010-05-15"] = Field(default="2010-05-15", alias="Version")
    visibility: Optional[VisibilityVariantYbdihoOrStr] = Field(default=UNSET, alias="Visibility")
    """The scope at which the extensions are visible and usable in CloudFormation operations. Valid values include:
    PRIVATE: Extensions that are visible and usable within this account and Region. This includes: Private extensions
    you have registered in this account and Region. Public extensions that you have activated in this account and
    Region. PUBLIC: Extensions that are publicly visible and available to be activated within any Amazon Web Services
    account. This includes extensions from Amazon Web Services and third-party publishers. The default is PRIVATE."""

    provisioning_type: Optional[ProvisioningTypeVariantKjntbbOrStr] = Field(default=UNSET, alias="ProvisioningType")
    """For resource types, the provisioning behavior of the resource type. CloudFormation determines the provisioning
    type during registration, based on the types of handlers in the schema handler package submitted. Valid values
    include: FULLY_MUTABLE: The resource type includes an update handler to process updates to the type during stack
    update operations. IMMUTABLE: The resource type doesn't include an update handler, so the type can't be updated and
    must instead be replaced during stack update operations. NON_PROVISIONABLE: The resource type doesn't include
    create, read, and delete handlers, and"""

    deprecated_status: Optional[DeprecatedStatusVariantIsoluaOrStr] = Field(default=UNSET, alias="DeprecatedStatus")
    """The deprecation status of the extension that you want to get summary information about. Valid values include:
    LIVE: The extension is registered for use in CloudFormation operations. DEPRECATED: The extension has been
    deregistered and can no longer be used in CloudFormation operations."""

    type_: Optional[TypeVariantFvirglOrStr] = Field(default=UNSET, alias="Type")
    """The type of extension."""

    filters: Optional[TypeFilters] = Field(default=UNSET, alias="Filters")
    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of results to be returned with a single call. If the number of available results exceeds this
    maximum, the response includes a NextToken value that you can assign to the NextToken request parameter to get the
    next set of results."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token for the next set of items to return. (You received this token from a previous call.)"""


class ActionListTypesRequestDict(TypedDict):
    action: Literal["ListTypes"]
    version: Literal["2010-05-15"]
    visibility: NotRequired[VisibilityVariantYbdihoOrStr]
    provisioning_type: NotRequired[ProvisioningTypeVariantKjntbbOrStr]
    deprecated_status: NotRequired[DeprecatedStatusVariantIsoluaOrStr]
    type_: NotRequired[TypeVariantFvirglOrStr]
    filters: NotRequired[TypeFiltersDict]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
