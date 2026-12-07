from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Category(str, Enum):
    """The category of extensions to return. REGISTERED: Private extensions that have been registered for this account
    and Region. ACTIVATED: Public extensions that have been activated for this account and Region. THIRD_PARTY:
    Extensions available for use from publishers other than Amazon. This includes: Private extensions registered in the
    account. Public extensions from publishers other than Amazon, whether activated or not. AWS_TYPES: Extensions
    available for use from Amazon."""

    REGISTERED = "REGISTERED"
    ACTIVATED = "ACTIVATED"
    THIRD_PARTY = "THIRD_PARTY"
    AWS_TYPES = "AWS_TYPES"

    __str__ = str.__str__


CategoryOrStr: TypeAlias = Annotated[Category | str, open_enum_validator(Category)]
