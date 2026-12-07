from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Visibility(str, Enum):
    """The scope at which the extension is visible and usable in CloudFormation operations. Valid values include:
    PRIVATE: The extension is only visible and usable within the account in which it is registered. CloudFormation marks
    any extensions you register as PRIVATE. PUBLIC: The extension is publicly visible and usable within any Amazon Web
    Services account."""

    PUBLIC = "PUBLIC"
    PRIVATE = "PRIVATE"

    __str__ = str.__str__


VisibilityOrStr: TypeAlias = Annotated[Visibility | str, open_enum_validator(Visibility)]
