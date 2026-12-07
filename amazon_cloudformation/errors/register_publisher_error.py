from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

RegisterPublisherErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _RegisterPublisherError:
    def map(self, status_code: int, content: bytes) -> RegisterPublisherErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


register_publisher_error_mapper: Final[ErrorMapper[RegisterPublisherErrorBody]] = _RegisterPublisherError()
