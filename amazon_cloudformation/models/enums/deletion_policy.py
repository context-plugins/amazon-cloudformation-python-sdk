from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DeletionPolicy(str, Enum):
    """The DeletionPolicy assigned to resources in the generated template. Supported values are: DELETE - delete all
    resources when the stack is deleted. RETAIN - retain all resources when the stack is deleted. For more information,
    see DeletionPolicy attribute in the CloudFormation User Guide."""

    DELETE = "DELETE"
    RETAIN = "RETAIN"

    __str__ = str.__str__


DeletionPolicyOrStr: TypeAlias = Annotated[DeletionPolicy | str, open_enum_validator(DeletionPolicy)]
