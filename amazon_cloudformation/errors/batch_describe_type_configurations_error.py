from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

BatchDescribeTypeConfigurationsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _BatchDescribeTypeConfigurationsError:
    def map(self, status_code: int, content: bytes) -> BatchDescribeTypeConfigurationsErrorBody:
        match status_code:
            case 400 | 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


batch_describe_type_configurations_error_mapper: Final[
    ErrorMapper[BatchDescribeTypeConfigurationsErrorBody]
] = _BatchDescribeTypeConfigurationsError()
