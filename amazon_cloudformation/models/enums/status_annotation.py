from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAnnotation(str, Enum):
    """The status of the Hook invocation from the downstream service."""

    PASSED = "PASSED"
    FAILED = "FAILED"
    SKIPPED = "SKIPPED"

    __str__ = str.__str__


StatusAnnotationOrStr: TypeAlias = Annotated[StatusAnnotation | str, open_enum_validator(StatusAnnotation)]
