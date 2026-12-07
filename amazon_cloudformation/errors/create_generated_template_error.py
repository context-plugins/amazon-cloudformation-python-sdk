from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreateGeneratedTemplateErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreateGeneratedTemplateError:
    def map(self, status_code: int, content: bytes) -> CreateGeneratedTemplateErrorBody:
        match status_code:
            case 400 | 429:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_generated_template_error_mapper: Final[
    ErrorMapper[CreateGeneratedTemplateErrorBody]
] = _CreateGeneratedTemplateError()
