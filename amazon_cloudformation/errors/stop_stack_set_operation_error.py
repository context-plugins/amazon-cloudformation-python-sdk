from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

StopStackSetOperationErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _StopStackSetOperationError:
    def map(self, status_code: int, content: bytes) -> StopStackSetOperationErrorBody:
        match status_code:
            case 400 | 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


stop_stack_set_operation_error_mapper: Final[
    ErrorMapper[StopStackSetOperationErrorBody]
] = _StopStackSetOperationError()
