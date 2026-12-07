from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ImportStacksToStackSetErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ImportStacksToStackSetError:
    def map(self, status_code: int, content: bytes) -> ImportStacksToStackSetErrorBody:
        match status_code:
            case 400 | 404 | 409:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


import_stacks_to_stack_set_error_mapper: Final[
    ErrorMapper[ImportStacksToStackSetErrorBody]
] = _ImportStacksToStackSetError()
