from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListTypeRegistrationsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListTypeRegistrationsError:
    def map(self, status_code: int, content: bytes) -> ListTypeRegistrationsErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_type_registrations_error_mapper: Final[ErrorMapper[ListTypeRegistrationsErrorBody]] = _ListTypeRegistrationsError()
