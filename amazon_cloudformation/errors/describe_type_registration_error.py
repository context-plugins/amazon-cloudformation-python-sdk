from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeTypeRegistrationErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeTypeRegistrationError:
    def map(self, status_code: int, content: bytes) -> DescribeTypeRegistrationErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_type_registration_error_mapper: Final[
    ErrorMapper[DescribeTypeRegistrationErrorBody]
] = _DescribeTypeRegistrationError()
