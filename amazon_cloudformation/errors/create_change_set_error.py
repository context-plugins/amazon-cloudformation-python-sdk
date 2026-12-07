from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreateChangeSetErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreateChangeSetError:
    def map(self, status_code: int, content: bytes) -> CreateChangeSetErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_change_set_error_mapper: Final[ErrorMapper[CreateChangeSetErrorBody]] = _CreateChangeSetError()
