from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetTemplateSummary2ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetTemplateSummary2Error:
    def map(self, status_code: int, content: bytes) -> GetTemplateSummary2ErrorBody:
        match status_code:
            case 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_template_summary2_error_mapper: Final[ErrorMapper[GetTemplateSummary2ErrorBody]] = _GetTemplateSummary2Error()
