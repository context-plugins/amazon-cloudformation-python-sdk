from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

SetTypeDefaultVersionErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _SetTypeDefaultVersionError:
    def map(self, status_code: int, content: bytes) -> SetTypeDefaultVersionErrorBody:
        match status_code:
            case 400 | 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


set_type_default_version_error_mapper: Final[
    ErrorMapper[SetTypeDefaultVersionErrorBody]
] = _SetTypeDefaultVersionError()
