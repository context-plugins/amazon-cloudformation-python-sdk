from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ActivateOrganizationsAccessErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ActivateOrganizationsAccessError:
    def map(self, status_code: int, content: bytes) -> ActivateOrganizationsAccessErrorBody:
        match status_code:
            case 400 | 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


activate_organizations_access_error_mapper: Final[
    ErrorMapper[ActivateOrganizationsAccessErrorBody]
] = _ActivateOrganizationsAccessError()
