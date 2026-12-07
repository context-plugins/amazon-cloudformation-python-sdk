from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteStackSetErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteStackSetError:
    def map(self, status_code: int, content: bytes) -> DeleteStackSetErrorBody:
        match status_code:
            case 409:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_stack_set_error_mapper: Final[ErrorMapper[DeleteStackSetErrorBody]] = _DeleteStackSetError()
