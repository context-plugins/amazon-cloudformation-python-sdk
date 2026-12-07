from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StagesAvailable(str, Enum):
    ORIGINAL = "Original"
    PROCESSED = "Processed"

    __str__ = str.__str__


StagesAvailableOrStr: TypeAlias = Annotated[StagesAvailable | str, open_enum_validator(StagesAvailable)]
