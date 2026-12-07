from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListTypesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListTypesError:
    def map(self, status_code: int, content: bytes) -> ListTypesErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_types_error_mapper: Final[ErrorMapper[ListTypesErrorBody]] = _ListTypesError()
