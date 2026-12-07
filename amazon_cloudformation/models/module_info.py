from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ModuleInfo(SdkBaseModel):
    type_hierarchy: Optional[str] = Field(default=UNSET, alias="TypeHierarchy")
    """A concatenated list of the module type or types that contains the resource. Module types are listed starting with
    the inner-most nested module, and separated by /. In the following example, the resource was created from a module
    of type AWS::First::Example::MODULE, that's nested inside a parent module of type AWS::Second::Example::MODULE.
    AWS::First::Example::MODULE/AWS::Second::Example::MODULE"""

    logical_id_hierarchy: Optional[str] = Field(default=UNSET, alias="LogicalIdHierarchy")
    """A concatenated list of the logical IDs of the module or modules that contains the resource. Modules are listed
    starting with the inner-most nested module, and separated by /. In the following example, the resource was created
    from a module, moduleA, that's nested inside a parent module, moduleB. moduleA/moduleB For more information, see
    Reference module resources in CloudFormation templates in the CloudFormation User Guide."""


class ModuleInfoDict(TypedDict):
    type_hierarchy: NotRequired[str]
    logical_id_hierarchy: NotRequired[str]
