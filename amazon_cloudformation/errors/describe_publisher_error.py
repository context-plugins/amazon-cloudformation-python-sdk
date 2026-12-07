from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribePublisherErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribePublisherError:
    def map(self, status_code: int, content: bytes) -> DescribePublisherErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_publisher_error_mapper: Final[ErrorMapper[DescribePublisherErrorBody]] = _DescribePublisherError()
