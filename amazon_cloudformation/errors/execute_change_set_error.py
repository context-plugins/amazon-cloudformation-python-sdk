from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ExecuteChangeSetErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ExecuteChangeSetError:
    def map(self, status_code: int, content: bytes) -> ExecuteChangeSetErrorBody:
        match status_code:
            case 400 | 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


execute_change_set_error_mapper: Final[ErrorMapper[ExecuteChangeSetErrorBody]] = _ExecuteChangeSetError()
