from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeChangeSetErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeChangeSetError:
    def map(self, status_code: int, content: bytes) -> DescribeChangeSetErrorBody:
        match status_code:
            case 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_change_set_error_mapper: Final[ErrorMapper[DescribeChangeSetErrorBody]] = _DescribeChangeSetError()
