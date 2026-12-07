from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .resource_location import ResourceLocation, ResourceLocationDict


class ResourceMapping(SdkBaseModel):
    source: ResourceLocation = Field(alias="Source")
    destination: ResourceLocation = Field(alias="Destination")


class ResourceMappingDict(TypedDict):
    source: ResourceLocationDict
    destination: ResourceLocationDict
