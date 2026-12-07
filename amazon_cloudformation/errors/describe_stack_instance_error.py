from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeStackInstanceErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeStackInstanceError:
    def map(self, status_code: int, content: bytes) -> DescribeStackInstanceErrorBody:
        match status_code:
            case 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_stack_instance_error_mapper: Final[ErrorMapper[DescribeStackInstanceErrorBody]] = _DescribeStackInstanceError()
