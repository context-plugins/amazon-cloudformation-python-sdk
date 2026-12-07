from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PolicyAction(str, Enum):
    """The action that will be taken on the physical resource when the change set is executed. Delete The resource will
    be deleted. Retain The resource will be retained. Snapshot The resource will have a snapshot taken. ReplaceAndDelete
    The resource will be replaced and then deleted. ReplaceAndRetain The resource will be replaced and then retained.
    ReplaceAndSnapshot The resource will be replaced and then have a snapshot taken."""

    DELETE = "Delete"
    RETAIN = "Retain"
    SNAPSHOT = "Snapshot"
    REPLACE_AND_DELETE = "ReplaceAndDelete"
    REPLACE_AND_RETAIN = "ReplaceAndRetain"
    REPLACE_AND_SNAPSHOT = "ReplaceAndSnapshot"

    __str__ = str.__str__


PolicyActionOrStr: TypeAlias = Annotated[PolicyAction | str, open_enum_validator(PolicyAction)]
