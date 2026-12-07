from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteChangeSetErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteChangeSetError:
    def map(self, status_code: int, content: bytes) -> DeleteChangeSetErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_change_set_error_mapper: Final[ErrorMapper[DeleteChangeSetErrorBody]] = _DeleteChangeSetError()
