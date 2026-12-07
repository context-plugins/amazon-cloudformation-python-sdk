from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

RecordHandlerProgressErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _RecordHandlerProgressError:
    def map(self, status_code: int, content: bytes) -> RecordHandlerProgressErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


record_handler_progress_error_mapper: Final[ErrorMapper[RecordHandlerProgressErrorBody]] = _RecordHandlerProgressError()
