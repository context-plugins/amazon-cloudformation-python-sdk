from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AccountLimit(SdkBaseModel):
    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the account limit. Values: ConcurrentResourcesLimit | StackLimit | StackOutputsLimit"""

    value: Optional[int] = Field(default=UNSET, alias="Value")
    """The value that's associated with the account limit name."""


class AccountLimitDict(TypedDict):
    name: NotRequired[str]
    value: NotRequired[int]
