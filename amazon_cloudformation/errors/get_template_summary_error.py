from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetTemplateSummaryErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetTemplateSummaryError:
    def map(self, status_code: int, content: bytes) -> GetTemplateSummaryErrorBody:
        match status_code:
            case 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_template_summary_error_mapper: Final[ErrorMapper[GetTemplateSummaryErrorBody]] = _GetTemplateSummaryError()
