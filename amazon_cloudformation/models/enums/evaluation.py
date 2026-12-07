from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Evaluation(str, Enum):
    """Indicates whether CloudFormation can determine the target value, and whether the target value will change before
    you execute a change set. For Static evaluations, CloudFormation can determine that the target value will change,
    and its value. For example, if you directly modify the InstanceType property of an EC2 instance, CloudFormation
    knows that this property value will change, and its value, so this is a Static evaluation. For Dynamic evaluations,
    can't determine the target value because it depends on the result of an intrinsic function, such as a Ref or
    Fn::GetAtt intrinsic function, when"""

    STATIC = "Static"
    DYNAMIC = "Dynamic"

    __str__ = str.__str__


EvaluationOrStr: TypeAlias = Annotated[Evaluation | str, open_enum_validator(Evaluation)]
