from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeactivateOrganizationsAccessErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeactivateOrganizationsAccessError:
    def map(self, status_code: int, content: bytes) -> DeactivateOrganizationsAccessErrorBody:
        match status_code:
            case 400 | 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


deactivate_organizations_access_error_mapper: Final[
    ErrorMapper[DeactivateOrganizationsAccessErrorBody]
] = _DeactivateOrganizationsAccessError()
