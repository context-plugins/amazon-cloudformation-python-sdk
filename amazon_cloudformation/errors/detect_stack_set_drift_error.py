from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DetectStackSetDriftErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DetectStackSetDriftError:
    def map(self, status_code: int, content: bytes) -> DetectStackSetDriftErrorBody:
        match status_code:
            case 400 | 404 | 409:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


detect_stack_set_drift_error_mapper: Final[ErrorMapper[DetectStackSetDriftErrorBody]] = _DetectStackSetDriftError()
