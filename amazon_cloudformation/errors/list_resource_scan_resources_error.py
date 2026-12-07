from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListResourceScanResourcesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListResourceScanResourcesError:
    def map(self, status_code: int, content: bytes) -> ListResourceScanResourcesErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_resource_scan_resources_error_mapper: Final[
    ErrorMapper[ListResourceScanResourcesErrorBody]
] = _ListResourceScanResourcesError()
