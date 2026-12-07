from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Action(str, Enum):
    """The action that CloudFormation takes on the resource, such as Add (adds a new resource), Modify (changes a
    resource), Remove (deletes a resource), Import (imports a resource), Dynamic (exact action for the resource can't be
    determined), or SyncWithActual (resource will not be changed, only CloudFormation metadata will change)."""

    ADD = "Add"
    MODIFY = "Modify"
    REMOVE = "Remove"
    IMPORT = "Import"
    DYNAMIC = "Dynamic"
    SYNC_WITH_ACTUAL = "SyncWithActual"

    __str__ = str.__str__


ActionOrStr: TypeAlias = Annotated[Action | str, open_enum_validator(Action)]
