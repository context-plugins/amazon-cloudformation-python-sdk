from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

SetTypeConfigurationErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _SetTypeConfigurationError:
    def map(self, status_code: int, content: bytes) -> SetTypeConfigurationErrorBody:
        match status_code:
            case 400 | 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


set_type_configuration_error_mapper: Final[ErrorMapper[SetTypeConfigurationErrorBody]] = _SetTypeConfigurationError()
