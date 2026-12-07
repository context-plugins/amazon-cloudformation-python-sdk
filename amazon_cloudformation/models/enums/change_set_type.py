from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ChangeSetType(str, Enum):
    """The type of change set operation. To create a change set for a new stack, specify CREATE. To create a change set
    for an existing stack, specify UPDATE. To create a change set for an import operation, specify IMPORT. If you create
    a change set for a new stack, CloudFormation creates a stack with a unique stack ID, but no template or resources.
    The stack will be in the REVIEW_IN_PROGRESS state until you execute the change set. By default, CloudFormation
    specifies UPDATE. You can't use the UPDATE type to create a change set for a new stack or the CREATE type to create
    a change set for an existing"""

    CREATE = "CREATE"
    UPDATE = "UPDATE"
    IMPORT = "IMPORT"

    __str__ = str.__str__


ChangeSetTypeOrStr: TypeAlias = Annotated[ChangeSetType | str, open_enum_validator(ChangeSetType)]
