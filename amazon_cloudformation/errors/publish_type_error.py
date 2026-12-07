from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

PublishTypeErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _PublishTypeError:
    def map(self, status_code: int, content: bytes) -> PublishTypeErrorBody:
        match status_code:
            case 400 | 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


publish_type_error_mapper: Final[ErrorMapper[PublishTypeErrorBody]] = _PublishTypeError()
