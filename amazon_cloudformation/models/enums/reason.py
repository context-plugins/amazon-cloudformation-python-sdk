from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Reason(str, Enum):
    """Reason why drift was ignored for the attribute, can have 3 possible values: WRITE_ONLY_PROPERTY – Property is not
    included in read response for the resource’s live state. MANAGED_BY_AWS – Property is managed by an Amazon Web
    Services service and is expected to be dynamically modified. SENSITIVE_PROPERTY – Property has a sensitive value,
    such as an Amazon Web Services Secrets Manager value."""

    MANAGED_BY_AWS = "MANAGED_BY_AWS"
    WRITE_ONLY_PROPERTY = "WRITE_ONLY_PROPERTY"
    SENSITIVE_PROPERTY = "SENSITIVE_PROPERTY"

    __str__ = str.__str__


ReasonOrStr: TypeAlias = Annotated[Reason | str, open_enum_validator(Reason)]
