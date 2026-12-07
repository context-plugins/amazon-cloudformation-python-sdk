from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeGeneratedTemplateErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeGeneratedTemplateError:
    def map(self, status_code: int, content: bytes) -> DescribeGeneratedTemplateErrorBody:
        match status_code:
            case 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_generated_template_error_mapper: Final[
    ErrorMapper[DescribeGeneratedTemplateErrorBody]
] = _DescribeGeneratedTemplateError()
