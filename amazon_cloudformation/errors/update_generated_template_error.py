from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UpdateGeneratedTemplateErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UpdateGeneratedTemplateError:
    def map(self, status_code: int, content: bytes) -> UpdateGeneratedTemplateErrorBody:
        match status_code:
            case 400 | 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


update_generated_template_error_mapper: Final[
    ErrorMapper[UpdateGeneratedTemplateErrorBody]
] = _UpdateGeneratedTemplateError()
