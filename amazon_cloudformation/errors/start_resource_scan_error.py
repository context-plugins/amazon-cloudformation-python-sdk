from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

StartResourceScanErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _StartResourceScanError:
    def map(self, status_code: int, content: bytes) -> StartResourceScanErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


start_resource_scan_error_mapper: Final[ErrorMapper[StartResourceScanErrorBody]] = _StartResourceScanError()
