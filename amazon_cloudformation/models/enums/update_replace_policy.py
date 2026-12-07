from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class UpdateReplacePolicy(str, Enum):
    """The UpdateReplacePolicy assigned to resources in the generated template. Supported values are: DELETE - delete
    all resources when the resource is replaced during an update operation. RETAIN - retain all resources when the
    resource is replaced during an update operation. For more information, see UpdateReplacePolicy attribute in the
    CloudFormation User Guide."""

    DELETE = "DELETE"
    RETAIN = "RETAIN"

    __str__ = str.__str__


UpdateReplacePolicyOrStr: TypeAlias = Annotated[UpdateReplacePolicy | str, open_enum_validator(UpdateReplacePolicy)]
