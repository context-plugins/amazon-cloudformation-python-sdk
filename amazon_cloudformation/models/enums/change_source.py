from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ChangeSource(str, Enum):
    """The group to which the CausingEntity value belongs. There are five entity groups: ResourceReference entities are
    Ref intrinsic functions that refer to resources in the template, such as { "Ref" : "MyEC2InstanceResource" }.
    ParameterReference entities are Ref intrinsic functions that get template parameter values, such as { "Ref" :
    "MyPasswordParameter" }. ResourceAttribute entities are Fn::GetAtt intrinsic functions that get resource attribute
    values, such as { "Fn::GetAtt" : [ "MyEC2InstanceResource", "PublicDnsName" ] }. DirectModification entities are
    changes that are made directly to the t"""

    RESOURCE_REFERENCE = "ResourceReference"
    PARAMETER_REFERENCE = "ParameterReference"
    RESOURCE_ATTRIBUTE = "ResourceAttribute"
    DIRECT_MODIFICATION = "DirectModification"
    AUTOMATIC = "Automatic"
    NO_MODIFICATION = "NoModification"

    __str__ = str.__str__


ChangeSourceOrStr: TypeAlias = Annotated[ChangeSource | str, open_enum_validator(ChangeSource)]
