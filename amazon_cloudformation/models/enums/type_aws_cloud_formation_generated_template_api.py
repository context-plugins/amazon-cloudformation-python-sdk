from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeAwsCloudFormationGeneratedTemplateApi(str, Enum):
    """The type of this warning. For more information, see Resolve write-only properties in the CloudFormation User
    Guide. MUTUALLY_EXCLUSIVE_PROPERTIES - The resource requires mutually-exclusive write-only properties. The IaC
    generator selects one set of mutually exclusive properties and converts the included properties into parameters. The
    parameter names have a suffix OneOf and the parameter descriptions indicate that the corresponding property can be
    replaced with other exclusive properties. UNSUPPORTED_PROPERTIES - Unsupported properties are present in the
    resource. One example of unsupported pr"""

    MUTUALLY_EXCLUSIVE_PROPERTIES = "MUTUALLY_EXCLUSIVE_PROPERTIES"
    UNSUPPORTED_PROPERTIES = "UNSUPPORTED_PROPERTIES"
    MUTUALLY_EXCLUSIVE_TYPES = "MUTUALLY_EXCLUSIVE_TYPES"
    EXCLUDED_PROPERTIES = "EXCLUDED_PROPERTIES"
    EXCLUDED_RESOURCES = "EXCLUDED_RESOURCES"

    __str__ = str.__str__


TypeAwsCloudFormationGeneratedTemplateApiOrStr: TypeAlias = Annotated[
    TypeAwsCloudFormationGeneratedTemplateApi | str, open_enum_validator(TypeAwsCloudFormationGeneratedTemplateApi)
]
