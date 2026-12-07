from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UpdateStackSetErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UpdateStackSetError:
    def map(self, status_code: int, content: bytes) -> UpdateStackSetErrorBody:
        match status_code:
            case 400 | 404 | 409:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


update_stack_set_error_mapper: Final[ErrorMapper[UpdateStackSetErrorBody]] = _UpdateStackSetError()
