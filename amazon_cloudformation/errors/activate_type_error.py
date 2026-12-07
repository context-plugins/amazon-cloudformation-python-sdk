from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ActivateTypeErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ActivateTypeError:
    def map(self, status_code: int, content: bytes) -> ActivateTypeErrorBody:
        match status_code:
            case 400 | 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


activate_type_error_mapper: Final[ErrorMapper[ActivateTypeErrorBody]] = _ActivateTypeError()
