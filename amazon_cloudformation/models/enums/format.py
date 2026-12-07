from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Format(str, Enum):
    """The language to use to retrieve for the generated template. Supported values are: JSON YAML"""

    JSON = "JSON"
    YAML = "YAML"

    __str__ = str.__str__


FormatOrStr: TypeAlias = Annotated[Format | str, open_enum_validator(Format)]
