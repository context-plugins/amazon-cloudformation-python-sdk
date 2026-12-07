from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.difference_type import DifferenceTypeOrStr


class PropertyDifference(SdkBaseModel):
    property_path: str = Field(alias="PropertyPath")
    """The fully-qualified path to the resource property."""

    expected_value: str = Field(alias="ExpectedValue")
    """The expected property value of the resource property, as defined in the stack template and any values specified
    as template parameters."""

    actual_value: str = Field(alias="ActualValue")
    """The actual property value of the resource property."""

    difference_type: DifferenceTypeOrStr = Field(alias="DifferenceType")
    """The type of property difference. ADD: A value has been added to a resource property that's an array or list data
    type. REMOVE: The property has been removed from the current resource configuration. NOT_EQUAL: The current property
    value differs from its expected value (as defined in the stack template and any values specified as template
    parameters)."""


class PropertyDifferenceDict(TypedDict):
    property_path: str
    expected_value: str
    actual_value: str
    difference_type: DifferenceTypeOrStr
