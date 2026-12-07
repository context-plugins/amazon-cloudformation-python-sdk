from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.after_value_from import AfterValueFromOrStr
from .enums.attribute import AttributeOrStr
from .enums.attribute_change_type import AttributeChangeTypeOrStr
from .enums.before_value_from import BeforeValueFromOrStr
from .enums.requires_recreation import RequiresRecreationOrStr
from .live_resource_drift import LiveResourceDrift, LiveResourceDriftDict


class ResourceTargetDefinition(SdkBaseModel):
    attribute: Optional[AttributeOrStr] = Field(default=UNSET, alias="Attribute")
    """Indicates which resource attribute is triggering this update, such as a change in the resource attribute's
    Metadata, Properties, or Tags."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """If the Attribute value is Properties, the name of the property. For all other attributes, the value is null."""

    requires_recreation: Optional[RequiresRecreationOrStr] = Field(default=UNSET, alias="RequiresRecreation")
    """If the Attribute value is Properties, indicates whether a change to this property causes the resource to be
    recreated. The value can be Never, Always, or Conditionally. To determine the conditions for a Conditionally
    recreation, see the update behavior for that property in the Amazon Web Services resource and property types
    reference in the CloudFormation User Guide."""

    path: Optional[str] = Field(default=UNSET, alias="Path")
    """The property path of the property."""

    before_value: Optional[str] = Field(default=UNSET, alias="BeforeValue")
    """The value of the property before the change is executed. Large values can be truncated."""

    after_value: Optional[str] = Field(default=UNSET, alias="AfterValue")
    """The value of the property after the change is executed. Large values can be truncated."""

    before_value_from: Optional[BeforeValueFromOrStr] = Field(default=UNSET, alias="BeforeValueFrom")
    """Indicates the source of the before value. Valid values: ACTUAL_STATE – The before value represents current actual
    state. PREVIOUS_DEPLOYMENT_STATE – The before value represents the previous CloudFormation deployment state. Only
    present for drift-aware change sets."""

    after_value_from: Optional[AfterValueFromOrStr] = Field(default=UNSET, alias="AfterValueFrom")
    """Indicates the source of the after value. Valid value: TEMPLATE – The after value comes from the new template.
    Only present for drift-aware change sets."""

    drift: Optional[LiveResourceDrift] = Field(default=UNSET, alias="Drift")
    attribute_change_type: Optional[AttributeChangeTypeOrStr] = Field(default=UNSET, alias="AttributeChangeType")
    """The type of change to be made to the property if the change is executed. Add The item will be added. Remove The
    item will be removed. Modify The item will be modified. SyncWithActual The drift status of this item will be reset
    but the item will not be modified."""


class ResourceTargetDefinitionDict(TypedDict):
    attribute: NotRequired[AttributeOrStr]
    name: NotRequired[str]
    requires_recreation: NotRequired[RequiresRecreationOrStr]
    path: NotRequired[str]
    before_value: NotRequired[str]
    after_value: NotRequired[str]
    before_value_from: NotRequired[BeforeValueFromOrStr]
    after_value_from: NotRequired[AfterValueFromOrStr]
    drift: NotRequired[LiveResourceDriftDict]
    attribute_change_type: NotRequired[AttributeChangeTypeOrStr]
