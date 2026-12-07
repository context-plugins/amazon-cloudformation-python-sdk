from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListStackInstanceResourceDriftsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListStackInstanceResourceDriftsError:
    def map(self, status_code: int, content: bytes) -> ListStackInstanceResourceDriftsErrorBody:
        match status_code:
            case 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_stack_instance_resource_drifts_error_mapper: Final[
    ErrorMapper[ListStackInstanceResourceDriftsErrorBody]
] = _ListStackInstanceResourceDriftsError()
