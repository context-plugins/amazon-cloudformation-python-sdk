from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeStackSetOperationErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeStackSetOperationError:
    def map(self, status_code: int, content: bytes) -> DescribeStackSetOperationErrorBody:
        match status_code:
            case 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_stack_set_operation_error_mapper: Final[
    ErrorMapper[DescribeStackSetOperationErrorBody]
] = _DescribeStackSetOperationError()
