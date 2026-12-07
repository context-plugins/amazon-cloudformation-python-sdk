from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PublisherStatus(str, Enum):
    """Whether the publisher is verified. Currently, all registered publishers are verified."""

    VERIFIED = "VERIFIED"
    UNVERIFIED = "UNVERIFIED"

    __str__ = str.__str__


PublisherStatusOrStr: TypeAlias = Annotated[PublisherStatus | str, open_enum_validator(PublisherStatus)]
