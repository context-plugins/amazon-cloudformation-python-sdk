from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ProvisioningType(str, Enum):
    """For resource type extensions, the provisioning behavior of the resource type. CloudFormation determines the
    provisioning type during registration, based on the types of handlers in the schema handler package submitted. Valid
    values include: FULLY_MUTABLE: The resource type includes an update handler to process updates to the type during
    stack update operations. IMMUTABLE: The resource type doesn't include an update handler, so the type can't be
    updated and must instead be replaced during stack update operations. NON_PROVISIONABLE: The resource type doesn't
    include all the following handlers, a"""

    NON_PROVISIONABLE = "NON_PROVISIONABLE"
    IMMUTABLE = "IMMUTABLE"
    FULLY_MUTABLE = "FULLY_MUTABLE"

    __str__ = str.__str__


ProvisioningTypeOrStr: TypeAlias = Annotated[ProvisioningType | str, open_enum_validator(ProvisioningType)]
