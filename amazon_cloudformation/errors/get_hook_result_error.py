from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetHookResultErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetHookResultError:
    def map(self, status_code: int, content: bytes) -> GetHookResultErrorBody:
        match status_code:
            case 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_hook_result_error_mapper: Final[ErrorMapper[GetHookResultErrorBody]] = _GetHookResultError()
