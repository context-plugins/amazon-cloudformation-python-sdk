from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ContinueUpdateRollbackErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ContinueUpdateRollbackError:
    def map(self, status_code: int, content: bytes) -> ContinueUpdateRollbackErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


continue_update_rollback_error_mapper: Final[
    ErrorMapper[ContinueUpdateRollbackErrorBody]
] = _ContinueUpdateRollbackError()
