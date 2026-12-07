from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAwsCloudFormationGeneratedTemplateApi(str, Enum):
    """The status of the template generation. Supported values are: CreatePending - the creation of the template is
    pending. CreateInProgress - the creation of the template is in progress. DeletePending - the deletion of the
    template is pending. DeleteInProgress - the deletion of the template is in progress. UpdatePending - the update of
    the template is pending. UpdateInProgress - the update of the template is in progress. Failed - the template
    operation failed. Complete - the template operation is complete."""

    CREATE_PENDING = "CREATE_PENDING"
    UPDATE_PENDING = "UPDATE_PENDING"
    DELETE_PENDING = "DELETE_PENDING"
    CREATE_IN_PROGRESS = "CREATE_IN_PROGRESS"
    UPDATE_IN_PROGRESS = "UPDATE_IN_PROGRESS"
    DELETE_IN_PROGRESS = "DELETE_IN_PROGRESS"
    FAILED = "FAILED"
    COMPLETE = "COMPLETE"

    __str__ = str.__str__


StatusAwsCloudFormationGeneratedTemplateApiOrStr: TypeAlias = Annotated[
    StatusAwsCloudFormationGeneratedTemplateApi | str, open_enum_validator(StatusAwsCloudFormationGeneratedTemplateApi)
]
