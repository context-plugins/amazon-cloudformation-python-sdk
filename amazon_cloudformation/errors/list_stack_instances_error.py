from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListStackInstancesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListStackInstancesError:
    def map(self, status_code: int, content: bytes) -> ListStackInstancesErrorBody:
        match status_code:
            case 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_stack_instances_error_mapper: Final[ErrorMapper[ListStackInstancesErrorBody]] = _ListStackInstancesError()
