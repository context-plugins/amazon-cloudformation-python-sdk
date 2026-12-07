from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeregisterTypeErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeregisterTypeError:
    def map(self, status_code: int, content: bytes) -> DeregisterTypeErrorBody:
        match status_code:
            case 400 | 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


deregister_type_error_mapper: Final[ErrorMapper[DeregisterTypeErrorBody]] = _DeregisterTypeError()
