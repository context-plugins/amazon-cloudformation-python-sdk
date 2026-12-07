from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListTypeVersionsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListTypeVersionsError:
    def map(self, status_code: int, content: bytes) -> ListTypeVersionsErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_type_versions_error_mapper: Final[ErrorMapper[ListTypeVersionsErrorBody]] = _ListTypeVersionsError()
