from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ProvisioningTypeVariantKjntbb(str, Enum):
    """For resource types, the provisioning behavior of the resource type. CloudFormation determines the provisioning
    type during registration, based on the types of handlers in the schema handler package submitted. Valid values
    include: FULLY_MUTABLE: The resource type includes an update handler to process updates to the type during stack
    update operations. IMMUTABLE: The resource type doesn't include an update handler, so the type can't be updated and
    must instead be replaced during stack update operations. NON_PROVISIONABLE: The resource type doesn't include
    create, read, and delete handlers, and"""

    NON_PROVISIONABLE = "NON_PROVISIONABLE"
    IMMUTABLE = "IMMUTABLE"
    FULLY_MUTABLE = "FULLY_MUTABLE"

    __str__ = str.__str__


ProvisioningTypeVariantKjntbbOrStr: TypeAlias = Annotated[
    ProvisioningTypeVariantKjntbb | str, open_enum_validator(ProvisioningTypeVariantKjntbb)
]
