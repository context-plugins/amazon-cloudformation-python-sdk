from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AfterValueFrom(str, Enum):
    """Indicates the source of the after value. Valid value: TEMPLATE – The after value comes from the new template.
    Only present for drift-aware change sets."""

    TEMPLATE = "TEMPLATE"

    __str__ = str.__str__


AfterValueFromOrStr: TypeAlias = Annotated[AfterValueFrom | str, open_enum_validator(AfterValueFrom)]
