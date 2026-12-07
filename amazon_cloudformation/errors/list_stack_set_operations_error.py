from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListStackSetOperationsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListStackSetOperationsError:
    def map(self, status_code: int, content: bytes) -> ListStackSetOperationsErrorBody:
        match status_code:
            case 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_stack_set_operations_error_mapper: Final[
    ErrorMapper[ListStackSetOperationsErrorBody]
] = _ListStackSetOperationsError()
