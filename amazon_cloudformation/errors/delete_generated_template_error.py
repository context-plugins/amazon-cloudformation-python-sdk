from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteGeneratedTemplateErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteGeneratedTemplateError:
    def map(self, status_code: int, content: bytes) -> DeleteGeneratedTemplateErrorBody:
        match status_code:
            case 404 | 429:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_generated_template_error_mapper: Final[
    ErrorMapper[DeleteGeneratedTemplateErrorBody]
] = _DeleteGeneratedTemplateError()
