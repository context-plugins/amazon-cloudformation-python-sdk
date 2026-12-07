from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.change_source import ChangeSourceOrStr
from .enums.evaluation import EvaluationOrStr
from .resource_target_definition import ResourceTargetDefinition, ResourceTargetDefinitionDict


class ResourceChangeDetail(SdkBaseModel):
    target: Optional[ResourceTargetDefinition] = Field(default=UNSET, alias="Target")
    evaluation: Optional[EvaluationOrStr] = Field(default=UNSET, alias="Evaluation")
    """Indicates whether CloudFormation can determine the target value, and whether the target value will change before
    you execute a change set. For Static evaluations, CloudFormation can determine that the target value will change,
    and its value. For example, if you directly modify the InstanceType property of an EC2 instance, CloudFormation
    knows that this property value will change, and its value, so this is a Static evaluation. For Dynamic evaluations,
    can't determine the target value because it depends on the result of an intrinsic function, such as a Ref or
    Fn::GetAtt intrinsic function, when"""

    change_source: Optional[ChangeSourceOrStr] = Field(default=UNSET, alias="ChangeSource")
    """The group to which the CausingEntity value belongs. There are five entity groups: ResourceReference entities are
    Ref intrinsic functions that refer to resources in the template, such as { "Ref" : "MyEC2InstanceResource" }.
    ParameterReference entities are Ref intrinsic functions that get template parameter values, such as { "Ref" :
    "MyPasswordParameter" }. ResourceAttribute entities are Fn::GetAtt intrinsic functions that get resource attribute
    values, such as { "Fn::GetAtt" : [ "MyEC2InstanceResource", "PublicDnsName" ] }. DirectModification entities are
    changes that are made directly to the t"""

    causing_entity: Optional[str] = Field(default=UNSET, alias="CausingEntity")
    """The identity of the entity that triggered this change. This entity is a member of the group that's specified by
    the ChangeSource field. For example, if you modified the value of the KeyPairName parameter, the CausingEntity is
    the name of the parameter (KeyPairName). If the ChangeSource value is DirectModification, no value is given for
    CausingEntity."""


class ResourceChangeDetailDict(TypedDict):
    target: NotRequired[ResourceTargetDefinitionDict]
    evaluation: NotRequired[EvaluationOrStr]
    change_source: NotRequired[ChangeSourceOrStr]
    causing_entity: NotRequired[str]
