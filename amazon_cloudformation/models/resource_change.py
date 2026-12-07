from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.action import ActionOrStr
from .enums.policy_action import PolicyActionOrStr
from .enums.replacement import ReplacementOrStr
from .enums.resource_drift_status import ResourceDriftStatusOrStr
from .enums.scope import ScopeOrStr
from .module_info import ModuleInfo, ModuleInfoDict
from .resource_change_detail import ResourceChangeDetail, ResourceChangeDetailDict
from .resource_drift_ignored_attribute import ResourceDriftIgnoredAttribute, ResourceDriftIgnoredAttributeDict


class ResourceChange(SdkBaseModel):
    policy_action: Optional[PolicyActionOrStr] = Field(default=UNSET, alias="PolicyAction")
    """The action that will be taken on the physical resource when the change set is executed. Delete The resource will
    be deleted. Retain The resource will be retained. Snapshot The resource will have a snapshot taken. ReplaceAndDelete
    The resource will be replaced and then deleted. ReplaceAndRetain The resource will be replaced and then retained.
    ReplaceAndSnapshot The resource will be replaced and then have a snapshot taken."""

    action: Optional[ActionOrStr] = Field(default=UNSET, alias="Action")
    """The action that CloudFormation takes on the resource, such as Add (adds a new resource), Modify (changes a
    resource), Remove (deletes a resource), Import (imports a resource), Dynamic (exact action for the resource can't be
    determined), or SyncWithActual (resource will not be changed, only CloudFormation metadata will change)."""

    logical_resource_id: Optional[str] = Field(default=UNSET, alias="LogicalResourceId")
    """The resource's logical ID, which is defined in the stack's template."""

    physical_resource_id: Optional[str] = Field(default=UNSET, alias="PhysicalResourceId")
    """The resource's physical ID (resource name). Resources that you are adding don't have physical IDs because they
    haven't been created."""

    resource_type: Optional[str] = Field(default=UNSET, alias="ResourceType")
    """The type of CloudFormation resource, such as AWS::S3::Bucket."""

    replacement: Optional[ReplacementOrStr] = Field(default=UNSET, alias="Replacement")
    """For the Modify action, indicates whether CloudFormation will replace the resource by creating a new one and
    deleting the old one. This value depends on the value of the RequiresRecreation property in the
    ResourceTargetDefinition structure. For example, if the RequiresRecreation field is Always and the Evaluation field
    is Static, Replacement is True. If the RequiresRecreation field is Always and the Evaluation field is Dynamic,
    Replacement is Conditional. If you have multiple changes with different RequiresRecreation values, the Replacement
    value depends on the change with the most impact. A Re"""

    scope: Optional[list[ScopeOrStr]] = Field(default=UNSET, alias="Scope")
    """For the Modify action, indicates which resource attribute is triggering this update, such as a change in the
    resource attribute's Metadata, Properties, or Tags."""

    resource_drift_status: Optional[ResourceDriftStatusOrStr] = Field(default=UNSET, alias="ResourceDriftStatus")
    """The drift status of the resource. Valid values: IN_SYNC – The resource matches its template definition. MODIFIED
    – Resource properties were modified outside CloudFormation. DELETED – The resource was deleted outside
    CloudFormation. NOT_CHECKED – CloudFormation doesn’t currently return this value. UNKNOWN – Drift status could not
    be determined. UNSUPPORTED – Resource type does not support actual state comparison. Only present for drift-aware
    change sets."""

    resource_drift_ignored_attributes: Optional[list[ResourceDriftIgnoredAttribute]] = Field(
        default=UNSET, alias="ResourceDriftIgnoredAttributes"
    )
    """List of resource attributes for which drift was ignored."""

    details: Optional[list[ResourceChangeDetail]] = Field(default=UNSET, alias="Details")
    """For the Modify action, a list of ResourceChangeDetail structures that describes the changes that CloudFormation
    will make to the resource."""

    change_set_id: Optional[str] = Field(default=UNSET, alias="ChangeSetId")
    """The change set ID of the nested change set."""

    module_info: Optional[ModuleInfo] = Field(default=UNSET, alias="ModuleInfo")
    before_context: Optional[str] = Field(default=UNSET, alias="BeforeContext")
    """An encoded JSON string that contains the context of the resource before the change is executed."""

    after_context: Optional[str] = Field(default=UNSET, alias="AfterContext")
    """An encoded JSON string that contains the context of the resource after the change is executed."""

    previous_deployment_context: Optional[str] = Field(default=UNSET, alias="PreviousDeploymentContext")
    """Information about the resource's state from the previous CloudFormation deployment."""


class ResourceChangeDict(TypedDict):
    policy_action: NotRequired[PolicyActionOrStr]
    action: NotRequired[ActionOrStr]
    logical_resource_id: NotRequired[str]
    physical_resource_id: NotRequired[str]
    resource_type: NotRequired[str]
    replacement: NotRequired[ReplacementOrStr]
    scope: NotRequired[list[ScopeOrStr]]
    resource_drift_status: NotRequired[ResourceDriftStatusOrStr]
    resource_drift_ignored_attributes: NotRequired[list[ResourceDriftIgnoredAttributeDict]]
    details: NotRequired[list[ResourceChangeDetailDict]]
    change_set_id: NotRequired[str]
    module_info: NotRequired[ModuleInfoDict]
    before_context: NotRequired[str]
    after_context: NotRequired[str]
    previous_deployment_context: NotRequired[str]
