from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteStackInstancesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteStackInstancesError:
    def map(self, status_code: int, content: bytes) -> DeleteStackInstancesErrorBody:
        match status_code:
            case 400 | 404 | 409:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_stack_instances_error_mapper: Final[ErrorMapper[DeleteStackInstancesErrorBody]] = _DeleteStackInstancesError()
