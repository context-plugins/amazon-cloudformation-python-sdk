from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeTestsStatus(str, Enum):
    """The contract test status of the registered extension version. To return the extension test status of a specific
    extension version, you must specify VersionId. This applies only to registered private extension versions.
    CloudFormation doesn't return this information for public extensions, whether they are activated in your account.
    PASSED: The extension has passed all its contract tests. An extension must have a test status of PASSED before it
    can be published. For more information, see Publishing extensions to make them available for public use in the
    CloudFormation Command Line Interface (CLI"""

    PASSED = "PASSED"
    FAILED = "FAILED"
    IN_PROGRESS = "IN_PROGRESS"
    NOT_TESTED = "NOT_TESTED"

    __str__ = str.__str__


TypeTestsStatusOrStr: TypeAlias = Annotated[TypeTestsStatus | str, open_enum_validator(TypeTestsStatus)]
