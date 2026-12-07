from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class VisibilityVariantYbdiho(str, Enum):
    """The scope at which the extensions are visible and usable in CloudFormation operations. Valid values include:
    PRIVATE: Extensions that are visible and usable within this account and Region. This includes: Private extensions
    you have registered in this account and Region. Public extensions that you have activated in this account and
    Region. PUBLIC: Extensions that are publicly visible and available to be activated within any Amazon Web Services
    account. This includes extensions from Amazon Web Services and third-party publishers. The default is PRIVATE."""

    PUBLIC = "PUBLIC"
    PRIVATE = "PRIVATE"

    __str__ = str.__str__


VisibilityVariantYbdihoOrStr: TypeAlias = Annotated[
    VisibilityVariantYbdiho | str, open_enum_validator(VisibilityVariantYbdiho)
]
