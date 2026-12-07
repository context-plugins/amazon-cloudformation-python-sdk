from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RequiresRecreation(str, Enum):
    """If the Attribute value is Properties, indicates whether a change to this property causes the resource to be
    recreated. The value can be Never, Always, or Conditionally. To determine the conditions for a Conditionally
    recreation, see the update behavior for that property in the Amazon Web Services resource and property types
    reference in the CloudFormation User Guide."""

    NEVER = "Never"
    CONDITIONALLY = "Conditionally"
    ALWAYS = "Always"

    __str__ = str.__str__


RequiresRecreationOrStr: TypeAlias = Annotated[RequiresRecreation | str, open_enum_validator(RequiresRecreation)]
