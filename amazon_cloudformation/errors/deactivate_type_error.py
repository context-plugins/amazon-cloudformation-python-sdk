from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeactivateTypeErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeactivateTypeError:
    def map(self, status_code: int, content: bytes) -> DeactivateTypeErrorBody:
        match status_code:
            case 400 | 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


deactivate_type_error_mapper: Final[ErrorMapper[DeactivateTypeErrorBody]] = _DeactivateTypeError()
