from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeResourceScanErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeResourceScanError:
    def map(self, status_code: int, content: bytes) -> DescribeResourceScanErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_resource_scan_error_mapper: Final[ErrorMapper[DescribeResourceScanErrorBody]] = _DescribeResourceScanError()
