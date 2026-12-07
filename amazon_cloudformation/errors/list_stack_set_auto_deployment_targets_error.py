from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListStackSetAutoDeploymentTargetsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListStackSetAutoDeploymentTargetsError:
    def map(self, status_code: int, content: bytes) -> ListStackSetAutoDeploymentTargetsErrorBody:
        match status_code:
            case 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_stack_set_auto_deployment_targets_error_mapper: Final[
    ErrorMapper[ListStackSetAutoDeploymentTargetsErrorBody]
] = _ListStackSetAutoDeploymentTargetsError()
