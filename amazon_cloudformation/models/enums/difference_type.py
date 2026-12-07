from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DifferenceType(str, Enum):
    """The type of property difference. ADD: A value has been added to a resource property that's an array or list data
    type. REMOVE: The property has been removed from the current resource configuration. NOT_EQUAL: The current property
    value differs from its expected value (as defined in the stack template and any values specified as template
    parameters)."""

    ADD = "ADD"
    REMOVE = "REMOVE"
    NOT_EQUAL = "NOT_EQUAL"

    __str__ = str.__str__


DifferenceTypeOrStr: TypeAlias = Annotated[DifferenceType | str, open_enum_validator(DifferenceType)]
