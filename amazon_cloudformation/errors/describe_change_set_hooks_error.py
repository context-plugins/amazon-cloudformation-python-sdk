from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeChangeSetHooksErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeChangeSetHooksError:
    def map(self, status_code: int, content: bytes) -> DescribeChangeSetHooksErrorBody:
        match status_code:
            case 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_change_set_hooks_error_mapper: Final[
    ErrorMapper[DescribeChangeSetHooksErrorBody]
] = _DescribeChangeSetHooksError()
