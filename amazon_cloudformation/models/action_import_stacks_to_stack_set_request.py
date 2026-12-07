from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.call_as_aws_cloud_formation_stacks_api import CallAsAwsCloudFormationStacksApiOrStr
from .stack_set_operation_preferences import StackSetOperationPreferences, StackSetOperationPreferencesDict


class ActionImportStacksToStackSetRequest(SdkBaseModel):
    action: Literal["ImportStacksToStackSet"] = Field(default="ImportStacksToStackSet", alias="Action")
    version: Literal["2010-05-15"] = Field(default="2010-05-15", alias="Version")
    stack_set_name: str = Field(alias="StackSetName")
    """The name of the StackSet. The name must be unique in the Region where you create your StackSet."""

    stack_ids: Optional[list[str]] = Field(default=UNSET, alias="StackIds")
    """The IDs of the stacks you are importing into a StackSet. You import up to 10 stacks per StackSet at a time.
    Specify either StackIds or StackIdsUrl."""

    stack_ids_url: Optional[str] = Field(default=UNSET, alias="StackIdsUrl")
    """The Amazon S3 URL which contains list of stack ids to be inputted. Specify either StackIds or StackIdsUrl."""

    organizational_unit_ids: Optional[list[str]] = Field(default=UNSET, alias="OrganizationalUnitIds")
    """The list of OU ID's to which the imported stacks must be mapped as deployment targets."""

    operation_preferences: Optional[StackSetOperationPreferences] = Field(default=UNSET, alias="OperationPreferences")
    operation_id: Optional[str] = Field(default=UNSET, alias="OperationId")
    """A unique, user defined, identifier for the StackSet operation."""

    call_as: Optional[CallAsAwsCloudFormationStacksApiOrStr] = Field(default=UNSET, alias="CallAs")
    """By default, SELF is specified. Use SELF for StackSets with self-managed permissions. If you are signed in to the
    management account, specify SELF. For service managed StackSets, specify DELEGATED_ADMIN."""


class ActionImportStacksToStackSetRequestDict(TypedDict):
    action: Literal["ImportStacksToStackSet"]
    version: Literal["2010-05-15"]
    stack_set_name: str
    stack_ids: NotRequired[list[str]]
    stack_ids_url: NotRequired[str]
    organizational_unit_ids: NotRequired[list[str]]
    operation_preferences: NotRequired[StackSetOperationPreferencesDict]
    operation_id: NotRequired[str]
    call_as: NotRequired[CallAsAwsCloudFormationStacksApiOrStr]
