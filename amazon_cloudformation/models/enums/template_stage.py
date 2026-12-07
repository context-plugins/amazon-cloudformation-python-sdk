from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TemplateStage(str, Enum):
    """For templates that include transforms, the stage of the template that CloudFormation returns. To get the
    user-submitted template, specify Original. To get the template after CloudFormation has processed all transforms,
    specify Processed. If the template doesn't include transforms, Original and Processed return the same template. By
    default, CloudFormation specifies Processed."""

    ORIGINAL = "Original"
    PROCESSED = "Processed"

    __str__ = str.__str__


TemplateStageOrStr: TypeAlias = Annotated[TemplateStage | str, open_enum_validator(TemplateStage)]
