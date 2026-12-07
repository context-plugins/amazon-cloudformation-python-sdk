from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.template_stage import TemplateStageOrStr


class ActionGetTemplateRequest(SdkBaseModel):
    action: Literal["GetTemplate"] = Field(default="GetTemplate", alias="Action")
    version: Literal["2010-05-15"] = Field(default="2010-05-15", alias="Version")
    stack_name: Optional[str] = Field(default=UNSET, alias="StackName")
    """The name or the unique stack ID that's associated with the stack, which aren't always interchangeable: Running
    stacks: You can specify either the stack's name or its unique stack ID. Deleted stacks: You must specify the unique
    stack ID."""

    change_set_name: Optional[str] = Field(default=UNSET, alias="ChangeSetName")
    """The name or Amazon Resource Name (ARN) of a change set for which CloudFormation returns the associated template.
    If you specify a name, you must also specify the StackName."""

    template_stage: Optional[TemplateStageOrStr] = Field(default=UNSET, alias="TemplateStage")
    """For templates that include transforms, the stage of the template that CloudFormation returns. To get the
    user-submitted template, specify Original. To get the template after CloudFormation has processed all transforms,
    specify Processed. If the template doesn't include transforms, Original and Processed return the same template. By
    default, CloudFormation specifies Processed."""


class ActionGetTemplateRequestDict(TypedDict):
    action: Literal["GetTemplate"]
    version: Literal["2010-05-15"]
    stack_name: NotRequired[str]
    change_set_name: NotRequired[str]
    template_stage: NotRequired[TemplateStageOrStr]
