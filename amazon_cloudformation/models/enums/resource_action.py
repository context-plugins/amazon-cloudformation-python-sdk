from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ResourceAction(str, Enum):
    """Specifies the action of the resource."""

    ADD = "Add"
    MODIFY = "Modify"
    REMOVE = "Remove"
    IMPORT = "Import"
    DYNAMIC = "Dynamic"
    SYNC_WITH_ACTUAL = "SyncWithActual"

    __str__ = str.__str__


ResourceActionOrStr: TypeAlias = Annotated[ResourceAction | str, open_enum_validator(ResourceAction)]
