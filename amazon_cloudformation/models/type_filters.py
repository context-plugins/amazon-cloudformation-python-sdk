from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.category import CategoryOrStr


class TypeFilters(SdkBaseModel):
    category: Optional[CategoryOrStr] = Field(default=UNSET, alias="Category")
    """The category of extensions to return. REGISTERED: Private extensions that have been registered for this account
    and Region. ACTIVATED: Public extensions that have been activated for this account and Region. THIRD_PARTY:
    Extensions available for use from publishers other than Amazon. This includes: Private extensions registered in the
    account. Public extensions from publishers other than Amazon, whether activated or not. AWS_TYPES: Extensions
    available for use from Amazon."""

    publisher_id: Optional[str] = Field(default=UNSET, alias="PublisherId")
    """The id of the publisher of the extension. Extensions published by Amazon aren't assigned a publisher ID. Use the
    AWS_TYPES category to specify a list of types published by Amazon."""

    type_name_prefix: Optional[str] = Field(default=UNSET, alias="TypeNamePrefix")
    """A prefix to use as a filter for results."""


class TypeFiltersDict(TypedDict):
    category: NotRequired[CategoryOrStr]
    publisher_id: NotRequired[str]
    type_name_prefix: NotRequired[str]
