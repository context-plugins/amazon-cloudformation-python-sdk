from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class EstimateTemplateCostOutput(SdkBaseModel):
    url: Optional[str] = Field(default=UNSET, alias="Url")
    """An Amazon Web Services Simple Monthly Calculator URL with a query string that describes the resources required to
    run the template."""


class EstimateTemplateCostOutputDict(TypedDict):
    url: NotRequired[str]
