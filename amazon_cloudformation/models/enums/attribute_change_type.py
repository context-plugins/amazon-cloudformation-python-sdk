from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AttributeChangeType(str, Enum):
    """The type of change to be made to the property if the change is executed. Add The item will be added. Remove The
    item will be removed. Modify The item will be modified. SyncWithActual The drift status of this item will be reset
    but the item will not be modified."""

    ADD = "Add"
    REMOVE = "Remove"
    MODIFY = "Modify"
    SYNC_WITH_ACTUAL = "SyncWithActual"

    __str__ = str.__str__


AttributeChangeTypeOrStr: TypeAlias = Annotated[AttributeChangeType | str, open_enum_validator(AttributeChangeType)]
