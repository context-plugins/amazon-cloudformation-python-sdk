from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.deletion_policy import DeletionPolicyOrStr
from .enums.update_replace_policy import UpdateReplacePolicyOrStr


class TemplateConfiguration(SdkBaseModel):
    deletion_policy: Optional[DeletionPolicyOrStr] = Field(default=UNSET, alias="DeletionPolicy")
    """The DeletionPolicy assigned to resources in the generated template. Supported values are: DELETE - delete all
    resources when the stack is deleted. RETAIN - retain all resources when the stack is deleted. For more information,
    see DeletionPolicy attribute in the CloudFormation User Guide."""

    update_replace_policy: Optional[UpdateReplacePolicyOrStr] = Field(default=UNSET, alias="UpdateReplacePolicy")
    """The UpdateReplacePolicy assigned to resources in the generated template. Supported values are: DELETE - delete
    all resources when the resource is replaced during an update operation. RETAIN - retain all resources when the
    resource is replaced during an update operation. For more information, see UpdateReplacePolicy attribute in the
    CloudFormation User Guide."""


class TemplateConfigurationDict(TypedDict):
    deletion_policy: NotRequired[DeletionPolicyOrStr]
    update_replace_policy: NotRequired[UpdateReplacePolicyOrStr]
