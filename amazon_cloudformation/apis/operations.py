from __future__ import annotations

from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RawError,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_empty_response,
    empty_response,
    form_body,
    param,
    raw_error_response,
    unwrap,
)
from ..errors.activate_organizations_access_error import (
    ActivateOrganizationsAccessErrorBody,
    activate_organizations_access_error_mapper,
)
from ..errors.activate_type_error import ActivateTypeErrorBody, activate_type_error_mapper
from ..errors.batch_describe_type_configurations_error import (
    BatchDescribeTypeConfigurationsErrorBody,
    batch_describe_type_configurations_error_mapper,
)
from ..errors.cancel_update_stack_error import CancelUpdateStackErrorBody, cancel_update_stack_error_mapper
from ..errors.continue_update_rollback_error import (
    ContinueUpdateRollbackErrorBody,
    continue_update_rollback_error_mapper,
)
from ..errors.deactivate_organizations_access_error import (
    DeactivateOrganizationsAccessErrorBody,
    deactivate_organizations_access_error_mapper,
)
from ..errors.deactivate_type_error import DeactivateTypeErrorBody, deactivate_type_error_mapper
from ..errors.describe_change_set_hooks_error import (
    DescribeChangeSetHooksErrorBody,
    describe_change_set_hooks_error_mapper,
)
from ..errors.describe_organizations_access_error import (
    DescribeOrganizationsAccessErrorBody,
    describe_organizations_access_error_mapper,
)
from ..errors.describe_publisher_error import DescribePublisherErrorBody, describe_publisher_error_mapper
from ..errors.describe_type_registration_error import (
    DescribeTypeRegistrationErrorBody,
    describe_type_registration_error_mapper,
)
from ..errors.detect_stack_set_drift_error import DetectStackSetDriftErrorBody, detect_stack_set_drift_error_mapper
from ..errors.get_hook_result_error import GetHookResultErrorBody, get_hook_result_error_mapper
from ..errors.get_template_summary_error import GetTemplateSummaryErrorBody, get_template_summary_error_mapper
from ..errors.list_hook_results_error import ListHookResultsErrorBody, list_hook_results_error_mapper
from ..errors.list_resource_scan_related_resources_error import (
    ListResourceScanRelatedResourcesErrorBody,
    list_resource_scan_related_resources_error_mapper,
)
from ..errors.list_resource_scan_resources_error import (
    ListResourceScanResourcesErrorBody,
    list_resource_scan_resources_error_mapper,
)
from ..errors.list_stack_instance_resource_drifts_error import (
    ListStackInstanceResourceDriftsErrorBody,
    list_stack_instance_resource_drifts_error_mapper,
)
from ..errors.list_stack_set_auto_deployment_targets_error import (
    ListStackSetAutoDeploymentTargetsErrorBody,
    list_stack_set_auto_deployment_targets_error_mapper,
)
from ..errors.list_stack_set_operation_results_error import (
    ListStackSetOperationResultsErrorBody,
    list_stack_set_operation_results_error_mapper,
)
from ..errors.list_type_registrations_error import ListTypeRegistrationsErrorBody, list_type_registrations_error_mapper
from ..errors.list_type_versions_error import ListTypeVersionsErrorBody, list_type_versions_error_mapper
from ..errors.publish_type_error import PublishTypeErrorBody, publish_type_error_mapper
from ..errors.record_handler_progress_error import RecordHandlerProgressErrorBody, record_handler_progress_error_mapper
from ..errors.register_publisher_error import RegisterPublisherErrorBody, register_publisher_error_mapper
from ..errors.rollback_stack_error import RollbackStackErrorBody, rollback_stack_error_mapper
from ..errors.set_type_configuration_error import SetTypeConfigurationErrorBody, set_type_configuration_error_mapper
from ..errors.set_type_default_version_error import (
    SetTypeDefaultVersionErrorBody,
    set_type_default_version_error_mapper,
)
from ..models.action_activate_organizations_access_request import (
    ActionActivateOrganizationsAccessRequest,
    ActionActivateOrganizationsAccessRequestDict,
)
from ..models.action_activate_type_request import ActionActivateTypeRequest, ActionActivateTypeRequestDict
from ..models.action_batch_describe_type_configurations_request import (
    ActionBatchDescribeTypeConfigurationsRequest,
    ActionBatchDescribeTypeConfigurationsRequestDict,
)
from ..models.action_cancel_update_stack_request import (
    ActionCancelUpdateStackRequest,
    ActionCancelUpdateStackRequestDict,
)
from ..models.action_continue_update_rollback_request import (
    ActionContinueUpdateRollbackRequest,
    ActionContinueUpdateRollbackRequestDict,
)
from ..models.action_deactivate_organizations_access_request import (
    ActionDeactivateOrganizationsAccessRequest,
    ActionDeactivateOrganizationsAccessRequestDict,
)
from ..models.action_deactivate_type_request import ActionDeactivateTypeRequest, ActionDeactivateTypeRequestDict
from ..models.action_describe_account_limits_request import (
    ActionDescribeAccountLimitsRequest,
    ActionDescribeAccountLimitsRequestDict,
)
from ..models.action_describe_change_set_hooks_request import (
    ActionDescribeChangeSetHooksRequest,
    ActionDescribeChangeSetHooksRequestDict,
)
from ..models.action_describe_events_request import ActionDescribeEventsRequest, ActionDescribeEventsRequestDict
from ..models.action_describe_organizations_access_request import (
    ActionDescribeOrganizationsAccessRequest,
    ActionDescribeOrganizationsAccessRequestDict,
)
from ..models.action_describe_publisher_request import (
    ActionDescribePublisherRequest,
    ActionDescribePublisherRequestDict,
)
from ..models.action_describe_stack_drift_detection_status_request import (
    ActionDescribeStackDriftDetectionStatusRequest,
    ActionDescribeStackDriftDetectionStatusRequestDict,
)
from ..models.action_describe_stack_events_request import (
    ActionDescribeStackEventsRequest,
    ActionDescribeStackEventsRequestDict,
)
from ..models.action_describe_stack_resource_drifts_request import (
    ActionDescribeStackResourceDriftsRequest,
    ActionDescribeStackResourceDriftsRequestDict,
)
from ..models.action_describe_stack_resource_request import (
    ActionDescribeStackResourceRequest,
    ActionDescribeStackResourceRequestDict,
)
from ..models.action_describe_type_registration_request import (
    ActionDescribeTypeRegistrationRequest,
    ActionDescribeTypeRegistrationRequestDict,
)
from ..models.action_detect_stack_drift_request import ActionDetectStackDriftRequest, ActionDetectStackDriftRequestDict
from ..models.action_detect_stack_resource_drift_request import (
    ActionDetectStackResourceDriftRequest,
    ActionDetectStackResourceDriftRequestDict,
)
from ..models.action_detect_stack_set_drift_request import (
    ActionDetectStackSetDriftRequest,
    ActionDetectStackSetDriftRequestDict,
)
from ..models.action_estimate_template_cost_request import (
    ActionEstimateTemplateCostRequest,
    ActionEstimateTemplateCostRequestDict,
)
from ..models.action_get_hook_result_request import ActionGetHookResultRequest, ActionGetHookResultRequestDict
from ..models.action_get_stack_policy_request import ActionGetStackPolicyRequest, ActionGetStackPolicyRequestDict
from ..models.action_get_template_summary_request import (
    ActionGetTemplateSummaryRequest,
    ActionGetTemplateSummaryRequestDict,
)
from ..models.action_list_exports_request import ActionListExportsRequest, ActionListExportsRequestDict
from ..models.action_list_hook_results_request import ActionListHookResultsRequest, ActionListHookResultsRequestDict
from ..models.action_list_imports_request import ActionListImportsRequest, ActionListImportsRequestDict
from ..models.action_list_resource_scan_related_resources_request import (
    ActionListResourceScanRelatedResourcesRequest,
    ActionListResourceScanRelatedResourcesRequestDict,
)
from ..models.action_list_resource_scan_resources_request import (
    ActionListResourceScanResourcesRequest,
    ActionListResourceScanResourcesRequestDict,
)
from ..models.action_list_stack_instance_resource_drifts_request import (
    ActionListStackInstanceResourceDriftsRequest,
    ActionListStackInstanceResourceDriftsRequestDict,
)
from ..models.action_list_stack_refactor_actions_request import (
    ActionListStackRefactorActionsRequest,
    ActionListStackRefactorActionsRequestDict,
)
from ..models.action_list_stack_set_auto_deployment_targets_request import (
    ActionListStackSetAutoDeploymentTargetsRequest,
    ActionListStackSetAutoDeploymentTargetsRequestDict,
)
from ..models.action_list_stack_set_operation_results_request import (
    ActionListStackSetOperationResultsRequest,
    ActionListStackSetOperationResultsRequestDict,
)
from ..models.action_list_type_registrations_request import (
    ActionListTypeRegistrationsRequest,
    ActionListTypeRegistrationsRequestDict,
)
from ..models.action_list_type_versions_request import ActionListTypeVersionsRequest, ActionListTypeVersionsRequestDict
from ..models.action_publish_type_request import ActionPublishTypeRequest, ActionPublishTypeRequestDict
from ..models.action_record_handler_progress_request import (
    ActionRecordHandlerProgressRequest,
    ActionRecordHandlerProgressRequestDict,
)
from ..models.action_register_publisher_request import (
    ActionRegisterPublisherRequest,
    ActionRegisterPublisherRequestDict,
)
from ..models.action_rollback_stack_request import ActionRollbackStackRequest, ActionRollbackStackRequestDict
from ..models.action_set_stack_policy_request import ActionSetStackPolicyRequest, ActionSetStackPolicyRequestDict
from ..models.action_set_type_configuration_request import (
    ActionSetTypeConfigurationRequest,
    ActionSetTypeConfigurationRequestDict,
)
from ..models.action_set_type_default_version_request import (
    ActionSetTypeDefaultVersionRequest,
    ActionSetTypeDefaultVersionRequestDict,
)
from ..models.action_signal_resource_request import ActionSignalResourceRequest, ActionSignalResourceRequestDict
from ..models.action_update_termination_protection_request import (
    ActionUpdateTerminationProtectionRequest,
    ActionUpdateTerminationProtectionRequestDict,
)
from ..server.server import Server


class Operations:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = OperationsWithRawResponse(client, server, auth)

    def activate_organizations_access(
        self,
        body: ActionActivateOrganizationsAccessRequest | ActionActivateOrganizationsAccessRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Activate trusted access with Organizations. With trusted access between StackSets and Organizations
        activated, the management account has permissions to create and manage StackSets for your organization.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidOperationException OperationNotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.activate_organizations_access(body, request_options=request_options))

    def activate_type(
        self,
        body: ActionActivateTypeRequest | ActionActivateTypeRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Activates a public third-party extension, such as a resource or module, to make it available for use in stack
        templates in your current account and Region. It can also create CloudFormation Hooks, which allow you to
        evaluate resource configurations before CloudFormation provisions them. Hooks integrate with both CloudFormation
        and Cloud Control API operations. After you activate an extension, you can use SetTypeConfiguration to set
        specific properties for the extension. To see which extensions have been activated, use ListTypes. To see
        configuration details for an extension, use DescribeType. For more information, see Activate a third-party
        public extension in your account in the CloudFormation User Guide. For information about creating Hooks, see the
        CloudFormation Hooks User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CFNRegistryException TypeNotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.activate_type(body, request_options=request_options))

    def batch_describe_type_configurations(
        self,
        body: ActionBatchDescribeTypeConfigurationsRequest | ActionBatchDescribeTypeConfigurationsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns configuration data for the specified CloudFormation extensions, from the CloudFormation registry in
        your current account and Region. For more information, see Edit configuration data for extensions in your
        account in the CloudFormation User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CFNRegistryException TypeConfigurationNotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.batch_describe_type_configurations(body, request_options=request_options))

    def cancel_update_stack(
        self,
        body: ActionCancelUpdateStackRequest | ActionCancelUpdateStackRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Cancels an update on the specified stack. If the call completes successfully, the stack rolls back the update
        and reverts to the previous stack configuration. You can cancel only stacks that are in the UPDATE_IN_PROGRESS
        state.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: TokenAlreadyExistsException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.cancel_update_stack(body, request_options=request_options))

    def continue_update_rollback(
        self,
        body: ActionContinueUpdateRollbackRequest | ActionContinueUpdateRollbackRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Continues rolling back a stack from UPDATE_ROLLBACK_FAILED to UPDATE_ROLLBACK_COMPLETE state. Depending on
        the cause of the failure, you can manually fix the error and continue the rollback. By continuing the rollback,
        you can return your stack to a working state (the UPDATE_ROLLBACK_COMPLETE state) and then try to update the
        stack again. A stack enters the UPDATE_ROLLBACK_FAILED state when CloudFormation can't roll back all changes
        after a failed stack update. For example, this might occur when a stack attempts to roll back to an old database
        that was deleted outside of CloudFormation. Because CloudFormation doesn't know the instance was deleted, it
        assumes the instance still exists and attempts to roll back to it, causing the update rollback to fail. For more
        information, see Continue rolling back an update in the CloudFormation User Guide. For information for
        troubleshooting a failed update rollback, see Update rollback failed. ForceRollback and ResourcesToSkip are
        mutually exclusive. For details, see ContinueUpdateRollbackInput$ForceRollback.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: TokenAlreadyExistsException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.continue_update_rollback(body, request_options=request_options))

    def deactivate_organizations_access(
        self,
        body: ActionDeactivateOrganizationsAccessRequest | ActionDeactivateOrganizationsAccessRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deactivates trusted access with Organizations. If trusted access is deactivated, the management account does
        not have permissions to create and manage service-managed StackSets for your organization.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidOperationException OperationNotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.deactivate_organizations_access(body, request_options=request_options))

    def deactivate_type(
        self,
        body: ActionDeactivateTypeRequest | ActionDeactivateTypeRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deactivates a public third-party extension, such as a resource or module, or a CloudFormation Hook when you
        no longer use it. Deactivating an extension deletes the configuration details that are associated with it. To
        temporarily disable a CloudFormation Hook instead, you can use SetTypeConfiguration. Once deactivated, an
        extension can't be used in any CloudFormation operation. This includes stack update operations where the stack
        template includes the extension, even if no updates are being made to the extension. In addition, deactivated
        extensions aren't automatically updated if a new version of the extension is released. To see which extensions
        are currently activated, use ListTypes.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CFNRegistryException TypeNotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.deactivate_type(body, request_options=request_options))

    def describe_account_limits(
        self,
        body: ActionDescribeAccountLimitsRequest | ActionDescribeAccountLimitsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves your account's CloudFormation limits, such as the maximum number of stacks that you can create in
        your account. For more information about account limits, see Understand CloudFormation quotas in the
        CloudFormation User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_account_limits(body, request_options=request_options))

    def describe_change_set_hooks(
        self,
        body: ActionDescribeChangeSetHooksRequest | ActionDescribeChangeSetHooksRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns Hook-related information for the change set and a list of changes that CloudFormation makes when you
        run the change set.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ChangeSetNotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_change_set_hooks(body, request_options=request_options))

    def describe_events(
        self,
        body: ActionDescribeEventsRequest | ActionDescribeEventsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns CloudFormation events based on flexible query criteria. Groups events by operation ID, enabling you
        to focus on individual stack operations during deployment. An operation is any action performed on a stack,
        including stack lifecycle actions (Create, Update, Delete, Rollback), change set creation, nested stack
        creation, and automatic rollbacks triggered by failures. Each operation has a unique identifier (Operation ID)
        and represents a discrete change attempt on the stack. Returns different types of events including: Progress
        events - Status updates during stack operation execution. Validation errors - Failures from CloudFormation Early
        Validations. Provisioning errors - Resource creation and update failures. Hook invocation errors - Failures from
        CloudFormation Hook during stack operations. One of ChangeSetName, OperationId or StackName must be specified as
        input.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_events(body, request_options=request_options))

    def describe_organizations_access(
        self,
        body: ActionDescribeOrganizationsAccessRequest | ActionDescribeOrganizationsAccessRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves information about the account's OrganizationAccess status. This API can be called either by the
        management account or the delegated administrator by using the CallAs parameter. This API can also be called
        without the CallAs parameter by the management account.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidOperationException OperationNotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_organizations_access(body, request_options=request_options))

    def describe_publisher(
        self,
        body: ActionDescribePublisherRequest | ActionDescribePublisherRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns information about a CloudFormation extension publisher. If you don't supply a PublisherId, and you
        have registered as an extension publisher, DescribePublisher returns information about your own publisher
        account. For more information about registering as a publisher, see: RegisterPublisher Publishing extensions to
        make them available for public use in the CloudFormation Command Line Interface (CLI) User Guide

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CFNRegistryException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_publisher(body, request_options=request_options))

    def describe_stack_drift_detection_status(
        self,
        body: ActionDescribeStackDriftDetectionStatusRequest | ActionDescribeStackDriftDetectionStatusRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns information about a stack drift detection operation. A stack drift detection operation detects
        whether a stack's actual configuration differs, or has drifted, from its expected configuration, as defined in
        the stack template and any values specified as template parameters. A stack is considered to have drifted if one
        or more of its resources have drifted. For more information about stack and resource drift, see Detect unmanaged
        configuration changes to stacks and resources with drift detection. Use DetectStackDrift to initiate a stack
        drift detection operation. DetectStackDrift returns a StackDriftDetectionId you can use to monitor the progress
        of the operation using DescribeStackDriftDetectionStatus. Once the drift detection operation has completed, use
        DescribeStackResourceDrifts to return drift information about the stack and its resources.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.describe_stack_drift_detection_status(body, request_options=request_options)
        )

    def describe_stack_events(
        self,
        body: ActionDescribeStackEventsRequest | ActionDescribeStackEventsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns all stack related events for a specified stack in reverse chronological order. For more information
        about a stack's event history, see Understand CloudFormation stack creation events in the CloudFormation User
        Guide. You can list events for stacks that have failed to create or have been deleted by specifying the unique
        stack identifier (stack ID).

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_stack_events(body, request_options=request_options))

    def describe_stack_resource(
        self,
        body: ActionDescribeStackResourceRequest | ActionDescribeStackResourceRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a description of the specified resource in the specified stack. For deleted stacks,
        DescribeStackResource returns resource information for up to 90 days after the stack has been deleted.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_stack_resource(body, request_options=request_options))

    def describe_stack_resource_drifts(
        self,
        body: ActionDescribeStackResourceDriftsRequest | ActionDescribeStackResourceDriftsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns drift information for the resources that have been checked for drift in the specified stack. This
        includes actual and expected configuration values for resources where CloudFormation detects configuration
        drift. For a given stack, there will be one StackResourceDrift for each stack resource that has been checked for
        drift. Resources that haven't yet been checked for drift aren't included. Resources that don't currently support
        drift detection aren't checked, and so not included. For a list of resources that support drift detection, see
        Resource type support for imports and drift detection. Use DetectStackResourceDrift to detect drift on
        individual resources, or DetectStackDrift to detect drift on all supported resources for a given stack.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_stack_resource_drifts(body, request_options=request_options))

    def describe_type_registration(
        self,
        body: ActionDescribeTypeRegistrationRequest | ActionDescribeTypeRegistrationRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns information about an extension's registration, including its current status and type and version
        identifiers. When you initiate a registration request using RegisterType, you can then use
        DescribeTypeRegistration to monitor the progress of that registration request. Once the registration request has
        completed, use DescribeType to return detailed information about an extension.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CFNRegistryException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_type_registration(body, request_options=request_options))

    def detect_stack_drift(
        self,
        body: ActionDetectStackDriftRequest | ActionDetectStackDriftRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Detects whether a stack's actual configuration differs, or has drifted, from its expected configuration, as
        defined in the stack template and any values specified as template parameters. For each resource in the stack
        that supports drift detection, CloudFormation compares the actual configuration of the resource with its
        expected template configuration. Only resource properties explicitly defined in the stack template are checked
        for drift. A stack is considered to have drifted if one or more of its resources differ from their expected
        template configurations. For more information, see Detect unmanaged configuration changes to stacks and
        resources with drift detection. Use DetectStackDrift to detect drift on all supported resources for a given
        stack, or DetectStackResourceDrift to detect drift on individual resources. For a list of stack resources that
        currently support drift detection, see Resource type support for imports and drift detection. DetectStackDrift
        can take up to several minutes, depending on the number of resources contained within the stack. Use
        DescribeStackDriftDetectionStatus to monitor the progress of a detect stack drift operation. Once the drift
        detection opera

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.detect_stack_drift(body, request_options=request_options))

    def detect_stack_resource_drift(
        self,
        body: ActionDetectStackResourceDriftRequest | ActionDetectStackResourceDriftRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns information about whether a resource's actual configuration differs, or has drifted, from its
        expected configuration, as defined in the stack template and any values specified as template parameters. This
        information includes actual and expected property values for resources in which CloudFormation detects drift.
        Only resource properties explicitly defined in the stack template are checked for drift. For more information
        about stack and resource drift, see Detect unmanaged configuration changes to stacks and resources with drift
        detection. Use DetectStackResourceDrift to detect drift on individual resources, or DetectStackDrift to detect
        drift on all resources in a given stack that support drift detection. Resources that don't currently support
        drift detection can't be checked. For a list of resources that support drift detection, see Resource type
        support for imports and drift detection.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.detect_stack_resource_drift(body, request_options=request_options))

    def detect_stack_set_drift(
        self,
        body: ActionDetectStackSetDriftRequest | ActionDetectStackSetDriftRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Detect drift on a StackSet. When CloudFormation performs drift detection on a StackSet, it performs drift
        detection on the stack associated with each stack instance in the StackSet. For more information, see Performing
        drift detection on CloudFormation StackSets. DetectStackSetDrift returns the OperationId of the StackSet drift
        detection operation. Use this operation id with DescribeStackSetOperation to monitor the progress of the drift
        detection operation. The drift detection operation may take some time, depending on the number of stack
        instances included in the StackSet, in addition to the number of resources included in each stack. Once the
        operation has completed, use the following actions to return drift information: Use DescribeStackSet to return
        detailed information about the stack set, including detailed information about the last completed drift
        operation performed on the StackSet. (Information about drift operations that are in progress isn't included.)
        Use ListStackInstances to return a list of stack instances belonging to the StackSet, including the drift status
        and last drift time checked of each instance. Use DescribeStackInstance to return detailed information about

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidOperationException OperationInProgressException StackSetNotFoundException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.detect_stack_set_drift(body, request_options=request_options))

    def estimate_template_cost(
        self,
        body: ActionEstimateTemplateCostRequest | ActionEstimateTemplateCostRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the estimated monthly cost of a template. The return value is an Amazon Web Services Simple Monthly
        Calculator URL with a query string that describes the resources required to run the template.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.estimate_template_cost(body, request_options=request_options))

    def get_hook_result(
        self,
        body: ActionGetHookResultRequest | ActionGetHookResultRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves detailed information and remediation guidance for a Hook invocation result. If the Hook uses a KMS
        key to encrypt annotations, callers of the GetHookResult operation must have kms:Decrypt permissions. For more
        information, see KMS key policy and permissions for encrypting CloudFormation Hooks results at rest in the
        CloudFormation Hooks User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: HookResultNotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_hook_result(body, request_options=request_options))

    def get_stack_policy(
        self,
        body: ActionGetStackPolicyRequest | ActionGetStackPolicyRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the stack policy for a specified stack. If a stack doesn't have a policy, a null value is returned.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_stack_policy(body, request_options=request_options))

    def get_template_summary(
        self,
        body: ActionGetTemplateSummaryRequest | ActionGetTemplateSummaryRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns information about a new or existing template. The GetTemplateSummary action is useful for viewing
        parameter information, such as default parameter values and parameter types, before you create or update a stack
        or StackSet. You can use the GetTemplateSummary action when you submit a template, or you can get template
        information for a StackSet, or a running or deleted stack. For deleted stacks, GetTemplateSummary returns the
        template information for up to 90 days after the stack has been deleted. If the template doesn't exist, a
        ValidationError is returned.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: StackSetNotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_template_summary(body, request_options=request_options))

    def list_exports(
        self,
        body: ActionListExportsRequest | ActionListExportsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Lists all exported output values in the account and Region in which you call this action. Use this action to
        see the exported output values that you can import into other stacks. To import values, use the Fn::ImportValue
        function. For more information, see Get exported outputs from a deployed CloudFormation stack.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_exports(body, request_options=request_options))

    def list_hook_results(
        self,
        body: ActionListHookResultsRequest | ActionListHookResultsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns summaries of invoked Hooks. For more information, see View invocation summaries for CloudFormation
        Hooks in the CloudFormation Hooks User Guide. This operation supports the following parameter combinations: No
        parameters: Returns all Hook invocation summaries. TypeArn only: Returns summaries for a specific Hook. TypeArn
        and Status: Returns summaries for a specific Hook filtered by status. TargetId and TargetType: Returns summaries
        for a specific Hook invocation target.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: HookResultNotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_hook_results(body, request_options=request_options))

    def list_imports(
        self,
        body: ActionListImportsRequest | ActionListImportsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Lists all stacks that are importing an exported output value. To modify or remove an exported output value,
        first use this action to see which stacks are using it. To see the exported output values in your account, see
        ListExports. For more information about importing an exported output value, see the Fn::ImportValue function.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_imports(body, request_options=request_options))

    def list_resource_scan_related_resources(
        self,
        body: ActionListResourceScanRelatedResourcesRequest | ActionListResourceScanRelatedResourcesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the related resources for a list of resources from a resource scan. The response indicates whether each
        returned resource is already managed by CloudFormation.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceScanInProgressException; ResourceScanNotFoundException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.list_resource_scan_related_resources(body, request_options=request_options)
        )

    def list_resource_scan_resources(
        self,
        body: ActionListResourceScanResourcesRequest | ActionListResourceScanResourcesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the resources from a resource scan. The results can be filtered by resource identifier, resource type
        prefix, tag key, and tag value. Only resources that match all specified filters are returned. The response
        indicates whether each returned resource is already managed by CloudFormation.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceScanInProgressException; ResourceScanNotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_resource_scan_resources(body, request_options=request_options))

    def list_stack_instance_resource_drifts(
        self,
        body: ActionListStackInstanceResourceDriftsRequest | ActionListStackInstanceResourceDriftsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns drift information for resources in a stack instance. ListStackInstanceResourceDrifts returns drift
        information for the most recent drift detection operation. If an operation is in progress, it may only return
        partial results.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: OperationNotFoundException; StackInstanceNotFoundException; StackSetNotFoundException ``error`` is
                ``RawError``."""
        return unwrap(
            self._with_raw_response.list_stack_instance_resource_drifts(body, request_options=request_options)
        )

    def list_stack_refactor_actions(
        self,
        body: ActionListStackRefactorActionsRequest | ActionListStackRefactorActionsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the stack refactor actions that will be taken after calling the ExecuteStackRefactor action.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_stack_refactor_actions(body, request_options=request_options))

    def list_stack_set_auto_deployment_targets(
        self,
        body: ActionListStackSetAutoDeploymentTargetsRequest | ActionListStackSetAutoDeploymentTargetsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns summary information about deployment targets for a StackSet.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: StackSetNotFoundException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.list_stack_set_auto_deployment_targets(body, request_options=request_options)
        )

    def list_stack_set_operation_results(
        self,
        body: ActionListStackSetOperationResultsRequest | ActionListStackSetOperationResultsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns summary information about the results of a StackSet operation. This API provides eventually
        consistent reads meaning it may take some time but will eventually return the most up-to-date data.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: OperationNotFoundException; StackSetNotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_stack_set_operation_results(body, request_options=request_options))

    def list_type_registrations(
        self,
        body: ActionListTypeRegistrationsRequest | ActionListTypeRegistrationsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a list of registration tokens for the specified extension(s).

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CFNRegistryException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_type_registrations(body, request_options=request_options))

    def list_type_versions(
        self,
        body: ActionListTypeVersionsRequest | ActionListTypeVersionsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns summary information about the versions of an extension.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CFNRegistryException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_type_versions(body, request_options=request_options))

    def publish_type(
        self,
        body: ActionPublishTypeRequest | ActionPublishTypeRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Publishes the specified extension to the CloudFormation registry as a public extension in this Region. Public
        extensions are available for use by all CloudFormation users. For more information about publishing extensions,
        see Publishing extensions to make them available for public use in the CloudFormation Command Line Interface
        (CLI) User Guide. To publish an extension, you must be registered as a publisher with CloudFormation. For more
        information, see RegisterPublisher.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CFNRegistryException TypeNotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.publish_type(body, request_options=request_options))

    def record_handler_progress(
        self,
        body: ActionRecordHandlerProgressRequest | ActionRecordHandlerProgressRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Reports progress of a resource handler to CloudFormation. Reserved for use by the CloudFormation CLI. Don't
        use this API in your code.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidStateTransitionException; OperationStatusCheckFailedException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.record_handler_progress(body, request_options=request_options))

    def register_publisher(
        self,
        body: ActionRegisterPublisherRequest | ActionRegisterPublisherRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Registers your account as a publisher of public extensions in the CloudFormation registry. Public extensions
        are available for use by all CloudFormation users. This publisher ID applies to your account in all Amazon Web
        Services Regions. For information about requirements for registering as a public extension publisher, see
        Prerequisite: Registering your account to publish CloudFormation extensions in the CloudFormation Command Line
        Interface (CLI) User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CFNRegistryException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.register_publisher(body, request_options=request_options))

    def rollback_stack(
        self,
        body: ActionRollbackStackRequest | ActionRollbackStackRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """When specifying RollbackStack, you preserve the state of previously provisioned resources when an operation
        fails. You can check the status of the stack through the DescribeStacks operation. Rolls back the specified
        stack to the last known stable state from CREATE_FAILED or UPDATE_FAILED stack statuses. This operation will
        delete a stack if it doesn't contain a last known stable state. A last known stable state includes any status in
        a *_COMPLETE. This includes the following stack statuses. CREATE_COMPLETE UPDATE_COMPLETE
        UPDATE_ROLLBACK_COMPLETE IMPORT_COMPLETE IMPORT_ROLLBACK_COMPLETE

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: TokenAlreadyExistsException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.rollback_stack(body, request_options=request_options))

    def set_stack_policy(
        self,
        body: ActionSetStackPolicyRequest | ActionSetStackPolicyRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Sets a stack policy for a specified stack.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.set_stack_policy(body, request_options=request_options))

    def set_type_configuration(
        self,
        body: ActionSetTypeConfigurationRequest | ActionSetTypeConfigurationRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Specifies the configuration data for a CloudFormation extension, such as a resource or Hook, in the given
        account and Region. For more information, see Edit configuration data for extensions in your account in the
        CloudFormation User Guide. To view the current configuration data for an extension, refer to the
        ConfigurationSchema element of DescribeType. It's strongly recommended that you use dynamic references to
        restrict sensitive configuration definitions, such as third-party credentials. For more information, see Specify
        values stored in other services using dynamic references in the CloudFormation User Guide. For more information
        about setting the configuration data for resource types, see Defining the account-level configuration of an
        extension in the CloudFormation Command Line Interface (CLI) User Guide. For more information about setting the
        configuration data for Hooks, see the CloudFormation Hooks User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CFNRegistryException TypeNotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.set_type_configuration(body, request_options=request_options))

    def set_type_default_version(
        self,
        body: ActionSetTypeDefaultVersionRequest | ActionSetTypeDefaultVersionRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Specify the default version of an extension. The default version of an extension will be used in
        CloudFormation operations.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CFNRegistryException TypeNotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.set_type_default_version(body, request_options=request_options))

    def signal_resource(
        self,
        body: ActionSignalResourceRequest | ActionSignalResourceRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Sends a signal to the specified resource with a success or failure status. You can use the SignalResource
        operation in conjunction with a creation policy or update policy. CloudFormation doesn't proceed with a stack
        creation or update until resources receive the required number of signals or the timeout period is exceeded. The
        SignalResource operation is useful in cases where you want to send signals from anywhere other than an Amazon
        EC2 instance.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.signal_resource(body, request_options=request_options))

    def update_termination_protection(
        self,
        body: ActionUpdateTerminationProtectionRequest | ActionUpdateTerminationProtectionRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Updates termination protection for the specified stack. If a user attempts to delete a stack with termination
        protection enabled, the operation fails and the stack remains unchanged. For more information, see Protect a
        CloudFormation stack from being deleted in the CloudFormation User Guide. For nested stacks, termination
        protection is set on the root stack and can't be changed directly on the nested stack.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.update_termination_protection(body, request_options=request_options))

    @property
    def with_raw_response(self) -> OperationsWithRawResponse:
        return self._with_raw_response


class AsyncOperations:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncOperationsWithRawResponse(client, server, auth)

    async def activate_organizations_access(
        self,
        body: ActionActivateOrganizationsAccessRequest | ActionActivateOrganizationsAccessRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Activate trusted access with Organizations. With trusted access between StackSets and Organizations
        activated, the management account has permissions to create and manage StackSets for your organization.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidOperationException OperationNotFoundException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.activate_organizations_access(body, request_options=request_options)
        )

    async def activate_type(
        self,
        body: ActionActivateTypeRequest | ActionActivateTypeRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Activates a public third-party extension, such as a resource or module, to make it available for use in stack
        templates in your current account and Region. It can also create CloudFormation Hooks, which allow you to
        evaluate resource configurations before CloudFormation provisions them. Hooks integrate with both CloudFormation
        and Cloud Control API operations. After you activate an extension, you can use SetTypeConfiguration to set
        specific properties for the extension. To see which extensions have been activated, use ListTypes. To see
        configuration details for an extension, use DescribeType. For more information, see Activate a third-party
        public extension in your account in the CloudFormation User Guide. For information about creating Hooks, see the
        CloudFormation Hooks User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CFNRegistryException TypeNotFoundException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.activate_type(body, request_options=request_options))

    async def batch_describe_type_configurations(
        self,
        body: ActionBatchDescribeTypeConfigurationsRequest | ActionBatchDescribeTypeConfigurationsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns configuration data for the specified CloudFormation extensions, from the CloudFormation registry in
        your current account and Region. For more information, see Edit configuration data for extensions in your
        account in the CloudFormation User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CFNRegistryException TypeConfigurationNotFoundException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.batch_describe_type_configurations(body, request_options=request_options)
        )

    async def cancel_update_stack(
        self,
        body: ActionCancelUpdateStackRequest | ActionCancelUpdateStackRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Cancels an update on the specified stack. If the call completes successfully, the stack rolls back the update
        and reverts to the previous stack configuration. You can cancel only stacks that are in the UPDATE_IN_PROGRESS
        state.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: TokenAlreadyExistsException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.cancel_update_stack(body, request_options=request_options))

    async def continue_update_rollback(
        self,
        body: ActionContinueUpdateRollbackRequest | ActionContinueUpdateRollbackRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Continues rolling back a stack from UPDATE_ROLLBACK_FAILED to UPDATE_ROLLBACK_COMPLETE state. Depending on
        the cause of the failure, you can manually fix the error and continue the rollback. By continuing the rollback,
        you can return your stack to a working state (the UPDATE_ROLLBACK_COMPLETE state) and then try to update the
        stack again. A stack enters the UPDATE_ROLLBACK_FAILED state when CloudFormation can't roll back all changes
        after a failed stack update. For example, this might occur when a stack attempts to roll back to an old database
        that was deleted outside of CloudFormation. Because CloudFormation doesn't know the instance was deleted, it
        assumes the instance still exists and attempts to roll back to it, causing the update rollback to fail. For more
        information, see Continue rolling back an update in the CloudFormation User Guide. For information for
        troubleshooting a failed update rollback, see Update rollback failed. ForceRollback and ResourcesToSkip are
        mutually exclusive. For details, see ContinueUpdateRollbackInput$ForceRollback.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: TokenAlreadyExistsException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.continue_update_rollback(body, request_options=request_options))

    async def deactivate_organizations_access(
        self,
        body: ActionDeactivateOrganizationsAccessRequest | ActionDeactivateOrganizationsAccessRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deactivates trusted access with Organizations. If trusted access is deactivated, the management account does
        not have permissions to create and manage service-managed StackSets for your organization.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidOperationException OperationNotFoundException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.deactivate_organizations_access(body, request_options=request_options)
        )

    async def deactivate_type(
        self,
        body: ActionDeactivateTypeRequest | ActionDeactivateTypeRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deactivates a public third-party extension, such as a resource or module, or a CloudFormation Hook when you
        no longer use it. Deactivating an extension deletes the configuration details that are associated with it. To
        temporarily disable a CloudFormation Hook instead, you can use SetTypeConfiguration. Once deactivated, an
        extension can't be used in any CloudFormation operation. This includes stack update operations where the stack
        template includes the extension, even if no updates are being made to the extension. In addition, deactivated
        extensions aren't automatically updated if a new version of the extension is released. To see which extensions
        are currently activated, use ListTypes.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CFNRegistryException TypeNotFoundException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.deactivate_type(body, request_options=request_options))

    async def describe_account_limits(
        self,
        body: ActionDescribeAccountLimitsRequest | ActionDescribeAccountLimitsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves your account's CloudFormation limits, such as the maximum number of stacks that you can create in
        your account. For more information about account limits, see Understand CloudFormation quotas in the
        CloudFormation User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_account_limits(body, request_options=request_options))

    async def describe_change_set_hooks(
        self,
        body: ActionDescribeChangeSetHooksRequest | ActionDescribeChangeSetHooksRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns Hook-related information for the change set and a list of changes that CloudFormation makes when you
        run the change set.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ChangeSetNotFoundException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_change_set_hooks(body, request_options=request_options))

    async def describe_events(
        self,
        body: ActionDescribeEventsRequest | ActionDescribeEventsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns CloudFormation events based on flexible query criteria. Groups events by operation ID, enabling you
        to focus on individual stack operations during deployment. An operation is any action performed on a stack,
        including stack lifecycle actions (Create, Update, Delete, Rollback), change set creation, nested stack
        creation, and automatic rollbacks triggered by failures. Each operation has a unique identifier (Operation ID)
        and represents a discrete change attempt on the stack. Returns different types of events including: Progress
        events - Status updates during stack operation execution. Validation errors - Failures from CloudFormation Early
        Validations. Provisioning errors - Resource creation and update failures. Hook invocation errors - Failures from
        CloudFormation Hook during stack operations. One of ChangeSetName, OperationId or StackName must be specified as
        input.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_events(body, request_options=request_options))

    async def describe_organizations_access(
        self,
        body: ActionDescribeOrganizationsAccessRequest | ActionDescribeOrganizationsAccessRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves information about the account's OrganizationAccess status. This API can be called either by the
        management account or the delegated administrator by using the CallAs parameter. This API can also be called
        without the CallAs parameter by the management account.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidOperationException OperationNotFoundException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_organizations_access(body, request_options=request_options)
        )

    async def describe_publisher(
        self,
        body: ActionDescribePublisherRequest | ActionDescribePublisherRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns information about a CloudFormation extension publisher. If you don't supply a PublisherId, and you
        have registered as an extension publisher, DescribePublisher returns information about your own publisher
        account. For more information about registering as a publisher, see: RegisterPublisher Publishing extensions to
        make them available for public use in the CloudFormation Command Line Interface (CLI) User Guide

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CFNRegistryException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_publisher(body, request_options=request_options))

    async def describe_stack_drift_detection_status(
        self,
        body: ActionDescribeStackDriftDetectionStatusRequest | ActionDescribeStackDriftDetectionStatusRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns information about a stack drift detection operation. A stack drift detection operation detects
        whether a stack's actual configuration differs, or has drifted, from its expected configuration, as defined in
        the stack template and any values specified as template parameters. A stack is considered to have drifted if one
        or more of its resources have drifted. For more information about stack and resource drift, see Detect unmanaged
        configuration changes to stacks and resources with drift detection. Use DetectStackDrift to initiate a stack
        drift detection operation. DetectStackDrift returns a StackDriftDetectionId you can use to monitor the progress
        of the operation using DescribeStackDriftDetectionStatus. Once the drift detection operation has completed, use
        DescribeStackResourceDrifts to return drift information about the stack and its resources.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_stack_drift_detection_status(body, request_options=request_options)
        )

    async def describe_stack_events(
        self,
        body: ActionDescribeStackEventsRequest | ActionDescribeStackEventsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns all stack related events for a specified stack in reverse chronological order. For more information
        about a stack's event history, see Understand CloudFormation stack creation events in the CloudFormation User
        Guide. You can list events for stacks that have failed to create or have been deleted by specifying the unique
        stack identifier (stack ID).

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_stack_events(body, request_options=request_options))

    async def describe_stack_resource(
        self,
        body: ActionDescribeStackResourceRequest | ActionDescribeStackResourceRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a description of the specified resource in the specified stack. For deleted stacks,
        DescribeStackResource returns resource information for up to 90 days after the stack has been deleted.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_stack_resource(body, request_options=request_options))

    async def describe_stack_resource_drifts(
        self,
        body: ActionDescribeStackResourceDriftsRequest | ActionDescribeStackResourceDriftsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns drift information for the resources that have been checked for drift in the specified stack. This
        includes actual and expected configuration values for resources where CloudFormation detects configuration
        drift. For a given stack, there will be one StackResourceDrift for each stack resource that has been checked for
        drift. Resources that haven't yet been checked for drift aren't included. Resources that don't currently support
        drift detection aren't checked, and so not included. For a list of resources that support drift detection, see
        Resource type support for imports and drift detection. Use DetectStackResourceDrift to detect drift on
        individual resources, or DetectStackDrift to detect drift on all supported resources for a given stack.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_stack_resource_drifts(body, request_options=request_options)
        )

    async def describe_type_registration(
        self,
        body: ActionDescribeTypeRegistrationRequest | ActionDescribeTypeRegistrationRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns information about an extension's registration, including its current status and type and version
        identifiers. When you initiate a registration request using RegisterType, you can then use
        DescribeTypeRegistration to monitor the progress of that registration request. Once the registration request has
        completed, use DescribeType to return detailed information about an extension.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CFNRegistryException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_type_registration(body, request_options=request_options))

    async def detect_stack_drift(
        self,
        body: ActionDetectStackDriftRequest | ActionDetectStackDriftRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Detects whether a stack's actual configuration differs, or has drifted, from its expected configuration, as
        defined in the stack template and any values specified as template parameters. For each resource in the stack
        that supports drift detection, CloudFormation compares the actual configuration of the resource with its
        expected template configuration. Only resource properties explicitly defined in the stack template are checked
        for drift. A stack is considered to have drifted if one or more of its resources differ from their expected
        template configurations. For more information, see Detect unmanaged configuration changes to stacks and
        resources with drift detection. Use DetectStackDrift to detect drift on all supported resources for a given
        stack, or DetectStackResourceDrift to detect drift on individual resources. For a list of stack resources that
        currently support drift detection, see Resource type support for imports and drift detection. DetectStackDrift
        can take up to several minutes, depending on the number of resources contained within the stack. Use
        DescribeStackDriftDetectionStatus to monitor the progress of a detect stack drift operation. Once the drift
        detection opera

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.detect_stack_drift(body, request_options=request_options))

    async def detect_stack_resource_drift(
        self,
        body: ActionDetectStackResourceDriftRequest | ActionDetectStackResourceDriftRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns information about whether a resource's actual configuration differs, or has drifted, from its
        expected configuration, as defined in the stack template and any values specified as template parameters. This
        information includes actual and expected property values for resources in which CloudFormation detects drift.
        Only resource properties explicitly defined in the stack template are checked for drift. For more information
        about stack and resource drift, see Detect unmanaged configuration changes to stacks and resources with drift
        detection. Use DetectStackResourceDrift to detect drift on individual resources, or DetectStackDrift to detect
        drift on all resources in a given stack that support drift detection. Resources that don't currently support
        drift detection can't be checked. For a list of resources that support drift detection, see Resource type
        support for imports and drift detection.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.detect_stack_resource_drift(body, request_options=request_options))

    async def detect_stack_set_drift(
        self,
        body: ActionDetectStackSetDriftRequest | ActionDetectStackSetDriftRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Detect drift on a StackSet. When CloudFormation performs drift detection on a StackSet, it performs drift
        detection on the stack associated with each stack instance in the StackSet. For more information, see Performing
        drift detection on CloudFormation StackSets. DetectStackSetDrift returns the OperationId of the StackSet drift
        detection operation. Use this operation id with DescribeStackSetOperation to monitor the progress of the drift
        detection operation. The drift detection operation may take some time, depending on the number of stack
        instances included in the StackSet, in addition to the number of resources included in each stack. Once the
        operation has completed, use the following actions to return drift information: Use DescribeStackSet to return
        detailed information about the stack set, including detailed information about the last completed drift
        operation performed on the StackSet. (Information about drift operations that are in progress isn't included.)
        Use ListStackInstances to return a list of stack instances belonging to the StackSet, including the drift status
        and last drift time checked of each instance. Use DescribeStackInstance to return detailed information about

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidOperationException OperationInProgressException StackSetNotFoundException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.detect_stack_set_drift(body, request_options=request_options))

    async def estimate_template_cost(
        self,
        body: ActionEstimateTemplateCostRequest | ActionEstimateTemplateCostRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the estimated monthly cost of a template. The return value is an Amazon Web Services Simple Monthly
        Calculator URL with a query string that describes the resources required to run the template.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.estimate_template_cost(body, request_options=request_options))

    async def get_hook_result(
        self,
        body: ActionGetHookResultRequest | ActionGetHookResultRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves detailed information and remediation guidance for a Hook invocation result. If the Hook uses a KMS
        key to encrypt annotations, callers of the GetHookResult operation must have kms:Decrypt permissions. For more
        information, see KMS key policy and permissions for encrypting CloudFormation Hooks results at rest in the
        CloudFormation Hooks User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: HookResultNotFoundException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_hook_result(body, request_options=request_options))

    async def get_stack_policy(
        self,
        body: ActionGetStackPolicyRequest | ActionGetStackPolicyRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the stack policy for a specified stack. If a stack doesn't have a policy, a null value is returned.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_stack_policy(body, request_options=request_options))

    async def get_template_summary(
        self,
        body: ActionGetTemplateSummaryRequest | ActionGetTemplateSummaryRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns information about a new or existing template. The GetTemplateSummary action is useful for viewing
        parameter information, such as default parameter values and parameter types, before you create or update a stack
        or StackSet. You can use the GetTemplateSummary action when you submit a template, or you can get template
        information for a StackSet, or a running or deleted stack. For deleted stacks, GetTemplateSummary returns the
        template information for up to 90 days after the stack has been deleted. If the template doesn't exist, a
        ValidationError is returned.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: StackSetNotFoundException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_template_summary(body, request_options=request_options))

    async def list_exports(
        self,
        body: ActionListExportsRequest | ActionListExportsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists all exported output values in the account and Region in which you call this action. Use this action to
        see the exported output values that you can import into other stacks. To import values, use the Fn::ImportValue
        function. For more information, see Get exported outputs from a deployed CloudFormation stack.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.list_exports(body, request_options=request_options))

    async def list_hook_results(
        self,
        body: ActionListHookResultsRequest | ActionListHookResultsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns summaries of invoked Hooks. For more information, see View invocation summaries for CloudFormation
        Hooks in the CloudFormation Hooks User Guide. This operation supports the following parameter combinations: No
        parameters: Returns all Hook invocation summaries. TypeArn only: Returns summaries for a specific Hook. TypeArn
        and Status: Returns summaries for a specific Hook filtered by status. TargetId and TargetType: Returns summaries
        for a specific Hook invocation target.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: HookResultNotFoundException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.list_hook_results(body, request_options=request_options))

    async def list_imports(
        self,
        body: ActionListImportsRequest | ActionListImportsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists all stacks that are importing an exported output value. To modify or remove an exported output value,
        first use this action to see which stacks are using it. To see the exported output values in your account, see
        ListExports. For more information about importing an exported output value, see the Fn::ImportValue function.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.list_imports(body, request_options=request_options))

    async def list_resource_scan_related_resources(
        self,
        body: ActionListResourceScanRelatedResourcesRequest | ActionListResourceScanRelatedResourcesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the related resources for a list of resources from a resource scan. The response indicates whether each
        returned resource is already managed by CloudFormation.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceScanInProgressException; ResourceScanNotFoundException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_resource_scan_related_resources(body, request_options=request_options)
        )

    async def list_resource_scan_resources(
        self,
        body: ActionListResourceScanResourcesRequest | ActionListResourceScanResourcesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the resources from a resource scan. The results can be filtered by resource identifier, resource type
        prefix, tag key, and tag value. Only resources that match all specified filters are returned. The response
        indicates whether each returned resource is already managed by CloudFormation.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceScanInProgressException; ResourceScanNotFoundException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.list_resource_scan_resources(body, request_options=request_options))

    async def list_stack_instance_resource_drifts(
        self,
        body: ActionListStackInstanceResourceDriftsRequest | ActionListStackInstanceResourceDriftsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns drift information for resources in a stack instance. ListStackInstanceResourceDrifts returns drift
        information for the most recent drift detection operation. If an operation is in progress, it may only return
        partial results.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: OperationNotFoundException; StackInstanceNotFoundException; StackSetNotFoundException ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_stack_instance_resource_drifts(body, request_options=request_options)
        )

    async def list_stack_refactor_actions(
        self,
        body: ActionListStackRefactorActionsRequest | ActionListStackRefactorActionsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the stack refactor actions that will be taken after calling the ExecuteStackRefactor action.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.list_stack_refactor_actions(body, request_options=request_options))

    async def list_stack_set_auto_deployment_targets(
        self,
        body: ActionListStackSetAutoDeploymentTargetsRequest | ActionListStackSetAutoDeploymentTargetsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns summary information about deployment targets for a StackSet.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: StackSetNotFoundException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_stack_set_auto_deployment_targets(body, request_options=request_options)
        )

    async def list_stack_set_operation_results(
        self,
        body: ActionListStackSetOperationResultsRequest | ActionListStackSetOperationResultsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns summary information about the results of a StackSet operation. This API provides eventually
        consistent reads meaning it may take some time but will eventually return the most up-to-date data.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: OperationNotFoundException; StackSetNotFoundException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_stack_set_operation_results(body, request_options=request_options)
        )

    async def list_type_registrations(
        self,
        body: ActionListTypeRegistrationsRequest | ActionListTypeRegistrationsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a list of registration tokens for the specified extension(s).

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CFNRegistryException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.list_type_registrations(body, request_options=request_options))

    async def list_type_versions(
        self,
        body: ActionListTypeVersionsRequest | ActionListTypeVersionsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns summary information about the versions of an extension.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CFNRegistryException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.list_type_versions(body, request_options=request_options))

    async def publish_type(
        self,
        body: ActionPublishTypeRequest | ActionPublishTypeRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Publishes the specified extension to the CloudFormation registry as a public extension in this Region. Public
        extensions are available for use by all CloudFormation users. For more information about publishing extensions,
        see Publishing extensions to make them available for public use in the CloudFormation Command Line Interface
        (CLI) User Guide. To publish an extension, you must be registered as a publisher with CloudFormation. For more
        information, see RegisterPublisher.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CFNRegistryException TypeNotFoundException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.publish_type(body, request_options=request_options))

    async def record_handler_progress(
        self,
        body: ActionRecordHandlerProgressRequest | ActionRecordHandlerProgressRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Reports progress of a resource handler to CloudFormation. Reserved for use by the CloudFormation CLI. Don't
        use this API in your code.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidStateTransitionException; OperationStatusCheckFailedException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.record_handler_progress(body, request_options=request_options))

    async def register_publisher(
        self,
        body: ActionRegisterPublisherRequest | ActionRegisterPublisherRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Registers your account as a publisher of public extensions in the CloudFormation registry. Public extensions
        are available for use by all CloudFormation users. This publisher ID applies to your account in all Amazon Web
        Services Regions. For information about requirements for registering as a public extension publisher, see
        Prerequisite: Registering your account to publish CloudFormation extensions in the CloudFormation Command Line
        Interface (CLI) User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CFNRegistryException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.register_publisher(body, request_options=request_options))

    async def rollback_stack(
        self,
        body: ActionRollbackStackRequest | ActionRollbackStackRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """When specifying RollbackStack, you preserve the state of previously provisioned resources when an operation
        fails. You can check the status of the stack through the DescribeStacks operation. Rolls back the specified
        stack to the last known stable state from CREATE_FAILED or UPDATE_FAILED stack statuses. This operation will
        delete a stack if it doesn't contain a last known stable state. A last known stable state includes any status in
        a *_COMPLETE. This includes the following stack statuses. CREATE_COMPLETE UPDATE_COMPLETE
        UPDATE_ROLLBACK_COMPLETE IMPORT_COMPLETE IMPORT_ROLLBACK_COMPLETE

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: TokenAlreadyExistsException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.rollback_stack(body, request_options=request_options))

    async def set_stack_policy(
        self,
        body: ActionSetStackPolicyRequest | ActionSetStackPolicyRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Sets a stack policy for a specified stack.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.set_stack_policy(body, request_options=request_options))

    async def set_type_configuration(
        self,
        body: ActionSetTypeConfigurationRequest | ActionSetTypeConfigurationRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Specifies the configuration data for a CloudFormation extension, such as a resource or Hook, in the given
        account and Region. For more information, see Edit configuration data for extensions in your account in the
        CloudFormation User Guide. To view the current configuration data for an extension, refer to the
        ConfigurationSchema element of DescribeType. It's strongly recommended that you use dynamic references to
        restrict sensitive configuration definitions, such as third-party credentials. For more information, see Specify
        values stored in other services using dynamic references in the CloudFormation User Guide. For more information
        about setting the configuration data for resource types, see Defining the account-level configuration of an
        extension in the CloudFormation Command Line Interface (CLI) User Guide. For more information about setting the
        configuration data for Hooks, see the CloudFormation Hooks User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CFNRegistryException TypeNotFoundException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.set_type_configuration(body, request_options=request_options))

    async def set_type_default_version(
        self,
        body: ActionSetTypeDefaultVersionRequest | ActionSetTypeDefaultVersionRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Specify the default version of an extension. The default version of an extension will be used in
        CloudFormation operations.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CFNRegistryException TypeNotFoundException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.set_type_default_version(body, request_options=request_options))

    async def signal_resource(
        self,
        body: ActionSignalResourceRequest | ActionSignalResourceRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Sends a signal to the specified resource with a success or failure status. You can use the SignalResource
        operation in conjunction with a creation policy or update policy. CloudFormation doesn't proceed with a stack
        creation or update until resources receive the required number of signals or the timeout period is exceeded. The
        SignalResource operation is useful in cases where you want to send signals from anywhere other than an Amazon
        EC2 instance.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.signal_resource(body, request_options=request_options))

    async def update_termination_protection(
        self,
        body: ActionUpdateTerminationProtectionRequest | ActionUpdateTerminationProtectionRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Updates termination protection for the specified stack. If a user attempts to delete a stack with termination
        protection enabled, the operation fails and the stack remains unchanged. For more information, see Protect a
        CloudFormation stack from being deleted in the CloudFormation User Guide. For nested stacks, termination
        protection is set on the root stack and can't be changed directly on the nested stack.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.update_termination_protection(body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncOperationsWithRawResponse:
        return self._with_raw_response


class OperationsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def activate_organizations_access(
        self,
        body: ActionActivateOrganizationsAccessRequest | ActionActivateOrganizationsAccessRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ActivateOrganizationsAccessErrorBody]:
        """Activate trusted access with Organizations. With trusted access between StackSets and Organizations
        activated, the management account has permissions to create and manage StackSets for your organization.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ActivateOrganizationsAccess"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionActivateOrganizationsAccessRequest | ActionActivateOrganizationsAccessRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=activate_organizations_access_error_mapper,
            request_options=request_options,
        )

    def activate_type(
        self,
        body: ActionActivateTypeRequest | ActionActivateTypeRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ActivateTypeErrorBody]:
        """Activates a public third-party extension, such as a resource or module, to make it available for use in stack
        templates in your current account and Region. It can also create CloudFormation Hooks, which allow you to
        evaluate resource configurations before CloudFormation provisions them. Hooks integrate with both CloudFormation
        and Cloud Control API operations. After you activate an extension, you can use SetTypeConfiguration to set
        specific properties for the extension. To see which extensions have been activated, use ListTypes. To see
        configuration details for an extension, use DescribeType. For more information, see Activate a third-party
        public extension in your account in the CloudFormation User Guide. For information about creating Hooks, see the
        CloudFormation Hooks User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ActivateType"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionActivateTypeRequest | ActionActivateTypeRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=activate_type_error_mapper,
            request_options=request_options,
        )

    def batch_describe_type_configurations(
        self,
        body: ActionBatchDescribeTypeConfigurationsRequest | ActionBatchDescribeTypeConfigurationsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, BatchDescribeTypeConfigurationsErrorBody]:
        """Returns configuration data for the specified CloudFormation extensions, from the CloudFormation registry in
        your current account and Region. For more information, see Edit configuration data for extensions in your
        account in the CloudFormation User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=BatchDescribeTypeConfigurations"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionBatchDescribeTypeConfigurationsRequest | ActionBatchDescribeTypeConfigurationsRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=batch_describe_type_configurations_error_mapper,
            request_options=request_options,
        )

    def cancel_update_stack(
        self,
        body: ActionCancelUpdateStackRequest | ActionCancelUpdateStackRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CancelUpdateStackErrorBody]:
        """Cancels an update on the specified stack. If the call completes successfully, the stack rolls back the update
        and reverts to the previous stack configuration. You can cancel only stacks that are in the UPDATE_IN_PROGRESS
        state.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CancelUpdateStack"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionCancelUpdateStackRequest | ActionCancelUpdateStackRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=cancel_update_stack_error_mapper,
            request_options=request_options,
        )

    def continue_update_rollback(
        self,
        body: ActionContinueUpdateRollbackRequest | ActionContinueUpdateRollbackRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ContinueUpdateRollbackErrorBody]:
        """Continues rolling back a stack from UPDATE_ROLLBACK_FAILED to UPDATE_ROLLBACK_COMPLETE state. Depending on
        the cause of the failure, you can manually fix the error and continue the rollback. By continuing the rollback,
        you can return your stack to a working state (the UPDATE_ROLLBACK_COMPLETE state) and then try to update the
        stack again. A stack enters the UPDATE_ROLLBACK_FAILED state when CloudFormation can't roll back all changes
        after a failed stack update. For example, this might occur when a stack attempts to roll back to an old database
        that was deleted outside of CloudFormation. Because CloudFormation doesn't know the instance was deleted, it
        assumes the instance still exists and attempts to roll back to it, causing the update rollback to fail. For more
        information, see Continue rolling back an update in the CloudFormation User Guide. For information for
        troubleshooting a failed update rollback, see Update rollback failed. ForceRollback and ResourcesToSkip are
        mutually exclusive. For details, see ContinueUpdateRollbackInput$ForceRollback.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ContinueUpdateRollback"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionContinueUpdateRollbackRequest | ActionContinueUpdateRollbackRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=continue_update_rollback_error_mapper,
            request_options=request_options,
        )

    def deactivate_organizations_access(
        self,
        body: ActionDeactivateOrganizationsAccessRequest | ActionDeactivateOrganizationsAccessRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeactivateOrganizationsAccessErrorBody]:
        """Deactivates trusted access with Organizations. If trusted access is deactivated, the management account does
        not have permissions to create and manage service-managed StackSets for your organization.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeactivateOrganizationsAccess"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDeactivateOrganizationsAccessRequest | ActionDeactivateOrganizationsAccessRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=deactivate_organizations_access_error_mapper,
            request_options=request_options,
        )

    def deactivate_type(
        self,
        body: ActionDeactivateTypeRequest | ActionDeactivateTypeRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeactivateTypeErrorBody]:
        """Deactivates a public third-party extension, such as a resource or module, or a CloudFormation Hook when you
        no longer use it. Deactivating an extension deletes the configuration details that are associated with it. To
        temporarily disable a CloudFormation Hook instead, you can use SetTypeConfiguration. Once deactivated, an
        extension can't be used in any CloudFormation operation. This includes stack update operations where the stack
        template includes the extension, even if no updates are being made to the extension. In addition, deactivated
        extensions aren't automatically updated if a new version of the extension is released. To see which extensions
        are currently activated, use ListTypes.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeactivateType"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDeactivateTypeRequest | ActionDeactivateTypeRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=deactivate_type_error_mapper,
            request_options=request_options,
        )

    def describe_account_limits(
        self,
        body: ActionDescribeAccountLimitsRequest | ActionDescribeAccountLimitsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Retrieves your account's CloudFormation limits, such as the maximum number of stacks that you can create in
        your account. For more information about account limits, see Understand CloudFormation quotas in the
        CloudFormation User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeAccountLimits"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeAccountLimitsRequest | ActionDescribeAccountLimitsRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def describe_change_set_hooks(
        self,
        body: ActionDescribeChangeSetHooksRequest | ActionDescribeChangeSetHooksRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeChangeSetHooksErrorBody]:
        """Returns Hook-related information for the change set and a list of changes that CloudFormation makes when you
        run the change set.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeChangeSetHooks"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeChangeSetHooksRequest | ActionDescribeChangeSetHooksRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_change_set_hooks_error_mapper,
            request_options=request_options,
        )

    def describe_events(
        self,
        body: ActionDescribeEventsRequest | ActionDescribeEventsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Returns CloudFormation events based on flexible query criteria. Groups events by operation ID, enabling you
        to focus on individual stack operations during deployment. An operation is any action performed on a stack,
        including stack lifecycle actions (Create, Update, Delete, Rollback), change set creation, nested stack
        creation, and automatic rollbacks triggered by failures. Each operation has a unique identifier (Operation ID)
        and represents a discrete change attempt on the stack. Returns different types of events including: Progress
        events - Status updates during stack operation execution. Validation errors - Failures from CloudFormation Early
        Validations. Provisioning errors - Resource creation and update failures. Hook invocation errors - Failures from
        CloudFormation Hook during stack operations. One of ChangeSetName, OperationId or StackName must be specified as
        input.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeEvents"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDescribeEventsRequest | ActionDescribeEventsRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def describe_organizations_access(
        self,
        body: ActionDescribeOrganizationsAccessRequest | ActionDescribeOrganizationsAccessRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeOrganizationsAccessErrorBody]:
        """Retrieves information about the account's OrganizationAccess status. This API can be called either by the
        management account or the delegated administrator by using the CallAs parameter. This API can also be called
        without the CallAs parameter by the management account.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeOrganizationsAccess"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeOrganizationsAccessRequest | ActionDescribeOrganizationsAccessRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_organizations_access_error_mapper,
            request_options=request_options,
        )

    def describe_publisher(
        self,
        body: ActionDescribePublisherRequest | ActionDescribePublisherRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribePublisherErrorBody]:
        """Returns information about a CloudFormation extension publisher. If you don't supply a PublisherId, and you
        have registered as an extension publisher, DescribePublisher returns information about your own publisher
        account. For more information about registering as a publisher, see: RegisterPublisher Publishing extensions to
        make them available for public use in the CloudFormation Command Line Interface (CLI) User Guide

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribePublisher"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDescribePublisherRequest | ActionDescribePublisherRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_publisher_error_mapper,
            request_options=request_options,
        )

    def describe_stack_drift_detection_status(
        self,
        body: ActionDescribeStackDriftDetectionStatusRequest | ActionDescribeStackDriftDetectionStatusRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Returns information about a stack drift detection operation. A stack drift detection operation detects
        whether a stack's actual configuration differs, or has drifted, from its expected configuration, as defined in
        the stack template and any values specified as template parameters. A stack is considered to have drifted if one
        or more of its resources have drifted. For more information about stack and resource drift, see Detect unmanaged
        configuration changes to stacks and resources with drift detection. Use DetectStackDrift to initiate a stack
        drift detection operation. DetectStackDrift returns a StackDriftDetectionId you can use to monitor the progress
        of the operation using DescribeStackDriftDetectionStatus. Once the drift detection operation has completed, use
        DescribeStackResourceDrifts to return drift information about the stack and its resources.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeStackDriftDetectionStatus"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    ActionDescribeStackDriftDetectionStatusRequest | ActionDescribeStackDriftDetectionStatusRequestDict
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def describe_stack_events(
        self,
        body: ActionDescribeStackEventsRequest | ActionDescribeStackEventsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Returns all stack related events for a specified stack in reverse chronological order. For more information
        about a stack's event history, see Understand CloudFormation stack creation events in the CloudFormation User
        Guide. You can list events for stacks that have failed to create or have been deleted by specifying the unique
        stack identifier (stack ID).

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeStackEvents"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeStackEventsRequest | ActionDescribeStackEventsRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def describe_stack_resource(
        self,
        body: ActionDescribeStackResourceRequest | ActionDescribeStackResourceRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Returns a description of the specified resource in the specified stack. For deleted stacks,
        DescribeStackResource returns resource information for up to 90 days after the stack has been deleted.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeStackResource"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeStackResourceRequest | ActionDescribeStackResourceRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def describe_stack_resource_drifts(
        self,
        body: ActionDescribeStackResourceDriftsRequest | ActionDescribeStackResourceDriftsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Returns drift information for the resources that have been checked for drift in the specified stack. This
        includes actual and expected configuration values for resources where CloudFormation detects configuration
        drift. For a given stack, there will be one StackResourceDrift for each stack resource that has been checked for
        drift. Resources that haven't yet been checked for drift aren't included. Resources that don't currently support
        drift detection aren't checked, and so not included. For a list of resources that support drift detection, see
        Resource type support for imports and drift detection. Use DetectStackResourceDrift to detect drift on
        individual resources, or DetectStackDrift to detect drift on all supported resources for a given stack.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeStackResourceDrifts"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeStackResourceDriftsRequest | ActionDescribeStackResourceDriftsRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def describe_type_registration(
        self,
        body: ActionDescribeTypeRegistrationRequest | ActionDescribeTypeRegistrationRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeTypeRegistrationErrorBody]:
        """Returns information about an extension's registration, including its current status and type and version
        identifiers. When you initiate a registration request using RegisterType, you can then use
        DescribeTypeRegistration to monitor the progress of that registration request. Once the registration request has
        completed, use DescribeType to return detailed information about an extension.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeTypeRegistration"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeTypeRegistrationRequest | ActionDescribeTypeRegistrationRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_type_registration_error_mapper,
            request_options=request_options,
        )

    def detect_stack_drift(
        self,
        body: ActionDetectStackDriftRequest | ActionDetectStackDriftRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Detects whether a stack's actual configuration differs, or has drifted, from its expected configuration, as
        defined in the stack template and any values specified as template parameters. For each resource in the stack
        that supports drift detection, CloudFormation compares the actual configuration of the resource with its
        expected template configuration. Only resource properties explicitly defined in the stack template are checked
        for drift. A stack is considered to have drifted if one or more of its resources differ from their expected
        template configurations. For more information, see Detect unmanaged configuration changes to stacks and
        resources with drift detection. Use DetectStackDrift to detect drift on all supported resources for a given
        stack, or DetectStackResourceDrift to detect drift on individual resources. For a list of stack resources that
        currently support drift detection, see Resource type support for imports and drift detection. DetectStackDrift
        can take up to several minutes, depending on the number of resources contained within the stack. Use
        DescribeStackDriftDetectionStatus to monitor the progress of a detect stack drift operation. Once the drift
        detection opera

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DetectStackDrift"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDetectStackDriftRequest | ActionDetectStackDriftRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def detect_stack_resource_drift(
        self,
        body: ActionDetectStackResourceDriftRequest | ActionDetectStackResourceDriftRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Returns information about whether a resource's actual configuration differs, or has drifted, from its
        expected configuration, as defined in the stack template and any values specified as template parameters. This
        information includes actual and expected property values for resources in which CloudFormation detects drift.
        Only resource properties explicitly defined in the stack template are checked for drift. For more information
        about stack and resource drift, see Detect unmanaged configuration changes to stacks and resources with drift
        detection. Use DetectStackResourceDrift to detect drift on individual resources, or DetectStackDrift to detect
        drift on all resources in a given stack that support drift detection. Resources that don't currently support
        drift detection can't be checked. For a list of resources that support drift detection, see Resource type
        support for imports and drift detection.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DetectStackResourceDrift"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDetectStackResourceDriftRequest | ActionDetectStackResourceDriftRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def detect_stack_set_drift(
        self,
        body: ActionDetectStackSetDriftRequest | ActionDetectStackSetDriftRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DetectStackSetDriftErrorBody]:
        """Detect drift on a StackSet. When CloudFormation performs drift detection on a StackSet, it performs drift
        detection on the stack associated with each stack instance in the StackSet. For more information, see Performing
        drift detection on CloudFormation StackSets. DetectStackSetDrift returns the OperationId of the StackSet drift
        detection operation. Use this operation id with DescribeStackSetOperation to monitor the progress of the drift
        detection operation. The drift detection operation may take some time, depending on the number of stack
        instances included in the StackSet, in addition to the number of resources included in each stack. Once the
        operation has completed, use the following actions to return drift information: Use DescribeStackSet to return
        detailed information about the stack set, including detailed information about the last completed drift
        operation performed on the StackSet. (Information about drift operations that are in progress isn't included.)
        Use ListStackInstances to return a list of stack instances belonging to the StackSet, including the drift status
        and last drift time checked of each instance. Use DescribeStackInstance to return detailed information about

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DetectStackSetDrift"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDetectStackSetDriftRequest | ActionDetectStackSetDriftRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=detect_stack_set_drift_error_mapper,
            request_options=request_options,
        )

    def estimate_template_cost(
        self,
        body: ActionEstimateTemplateCostRequest | ActionEstimateTemplateCostRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Returns the estimated monthly cost of a template. The return value is an Amazon Web Services Simple Monthly
        Calculator URL with a query string that describes the resources required to run the template.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=EstimateTemplateCost"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionEstimateTemplateCostRequest | ActionEstimateTemplateCostRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def get_hook_result(
        self,
        body: ActionGetHookResultRequest | ActionGetHookResultRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetHookResultErrorBody]:
        """Retrieves detailed information and remediation guidance for a Hook invocation result. If the Hook uses a KMS
        key to encrypt annotations, callers of the GetHookResult operation must have kms:Decrypt permissions. For more
        information, see KMS key policy and permissions for encrypting CloudFormation Hooks results at rest in the
        CloudFormation Hooks User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=GetHookResult"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionGetHookResultRequest | ActionGetHookResultRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_hook_result_error_mapper,
            request_options=request_options,
        )

    def get_stack_policy(
        self,
        body: ActionGetStackPolicyRequest | ActionGetStackPolicyRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Returns the stack policy for a specified stack. If a stack doesn't have a policy, a null value is returned.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=GetStackPolicy"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionGetStackPolicyRequest | ActionGetStackPolicyRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def get_template_summary(
        self,
        body: ActionGetTemplateSummaryRequest | ActionGetTemplateSummaryRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetTemplateSummaryErrorBody]:
        """Returns information about a new or existing template. The GetTemplateSummary action is useful for viewing
        parameter information, such as default parameter values and parameter types, before you create or update a stack
        or StackSet. You can use the GetTemplateSummary action when you submit a template, or you can get template
        information for a StackSet, or a running or deleted stack. For deleted stacks, GetTemplateSummary returns the
        template information for up to 90 days after the stack has been deleted. If the template doesn't exist, a
        ValidationError is returned.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=GetTemplateSummary"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionGetTemplateSummaryRequest | ActionGetTemplateSummaryRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_template_summary_error_mapper,
            request_options=request_options,
        )

    def list_exports(
        self,
        body: ActionListExportsRequest | ActionListExportsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Lists all exported output values in the account and Region in which you call this action. Use this action to
        see the exported output values that you can import into other stacks. To import values, use the Fn::ImportValue
        function. For more information, see Get exported outputs from a deployed CloudFormation stack.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ListExports"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionListExportsRequest | ActionListExportsRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def list_hook_results(
        self,
        body: ActionListHookResultsRequest | ActionListHookResultsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListHookResultsErrorBody]:
        """Returns summaries of invoked Hooks. For more information, see View invocation summaries for CloudFormation
        Hooks in the CloudFormation Hooks User Guide. This operation supports the following parameter combinations: No
        parameters: Returns all Hook invocation summaries. TypeArn only: Returns summaries for a specific Hook. TypeArn
        and Status: Returns summaries for a specific Hook filtered by status. TargetId and TargetType: Returns summaries
        for a specific Hook invocation target.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ListHookResults"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionListHookResultsRequest | ActionListHookResultsRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_hook_results_error_mapper,
            request_options=request_options,
        )

    def list_imports(
        self,
        body: ActionListImportsRequest | ActionListImportsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Lists all stacks that are importing an exported output value. To modify or remove an exported output value,
        first use this action to see which stacks are using it. To see the exported output values in your account, see
        ListExports. For more information about importing an exported output value, see the Fn::ImportValue function.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ListImports"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionListImportsRequest | ActionListImportsRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def list_resource_scan_related_resources(
        self,
        body: ActionListResourceScanRelatedResourcesRequest | ActionListResourceScanRelatedResourcesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListResourceScanRelatedResourcesErrorBody]:
        """Lists the related resources for a list of resources from a resource scan. The response indicates whether each
        returned resource is already managed by CloudFormation.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ListResourceScanRelatedResources"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    ActionListResourceScanRelatedResourcesRequest | ActionListResourceScanRelatedResourcesRequestDict
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_resource_scan_related_resources_error_mapper,
            request_options=request_options,
        )

    def list_resource_scan_resources(
        self,
        body: ActionListResourceScanResourcesRequest | ActionListResourceScanResourcesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListResourceScanResourcesErrorBody]:
        """Lists the resources from a resource scan. The results can be filtered by resource identifier, resource type
        prefix, tag key, and tag value. Only resources that match all specified filters are returned. The response
        indicates whether each returned resource is already managed by CloudFormation.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ListResourceScanResources"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionListResourceScanResourcesRequest | ActionListResourceScanResourcesRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_resource_scan_resources_error_mapper,
            request_options=request_options,
        )

    def list_stack_instance_resource_drifts(
        self,
        body: ActionListStackInstanceResourceDriftsRequest | ActionListStackInstanceResourceDriftsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListStackInstanceResourceDriftsErrorBody]:
        """Returns drift information for resources in a stack instance. ListStackInstanceResourceDrifts returns drift
        information for the most recent drift detection operation. If an operation is in progress, it may only return
        partial results.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ListStackInstanceResourceDrifts"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionListStackInstanceResourceDriftsRequest | ActionListStackInstanceResourceDriftsRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_stack_instance_resource_drifts_error_mapper,
            request_options=request_options,
        )

    def list_stack_refactor_actions(
        self,
        body: ActionListStackRefactorActionsRequest | ActionListStackRefactorActionsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Lists the stack refactor actions that will be taken after calling the ExecuteStackRefactor action.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ListStackRefactorActions"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionListStackRefactorActionsRequest | ActionListStackRefactorActionsRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def list_stack_set_auto_deployment_targets(
        self,
        body: ActionListStackSetAutoDeploymentTargetsRequest | ActionListStackSetAutoDeploymentTargetsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListStackSetAutoDeploymentTargetsErrorBody]:
        """Returns summary information about deployment targets for a StackSet.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ListStackSetAutoDeploymentTargets"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    ActionListStackSetAutoDeploymentTargetsRequest | ActionListStackSetAutoDeploymentTargetsRequestDict
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_stack_set_auto_deployment_targets_error_mapper,
            request_options=request_options,
        )

    def list_stack_set_operation_results(
        self,
        body: ActionListStackSetOperationResultsRequest | ActionListStackSetOperationResultsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListStackSetOperationResultsErrorBody]:
        """Returns summary information about the results of a StackSet operation. This API provides eventually
        consistent reads meaning it may take some time but will eventually return the most up-to-date data.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ListStackSetOperationResults"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionListStackSetOperationResultsRequest | ActionListStackSetOperationResultsRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_stack_set_operation_results_error_mapper,
            request_options=request_options,
        )

    def list_type_registrations(
        self,
        body: ActionListTypeRegistrationsRequest | ActionListTypeRegistrationsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListTypeRegistrationsErrorBody]:
        """Returns a list of registration tokens for the specified extension(s).

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ListTypeRegistrations"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionListTypeRegistrationsRequest | ActionListTypeRegistrationsRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_type_registrations_error_mapper,
            request_options=request_options,
        )

    def list_type_versions(
        self,
        body: ActionListTypeVersionsRequest | ActionListTypeVersionsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListTypeVersionsErrorBody]:
        """Returns summary information about the versions of an extension.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ListTypeVersions"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionListTypeVersionsRequest | ActionListTypeVersionsRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_type_versions_error_mapper,
            request_options=request_options,
        )

    def publish_type(
        self,
        body: ActionPublishTypeRequest | ActionPublishTypeRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, PublishTypeErrorBody]:
        """Publishes the specified extension to the CloudFormation registry as a public extension in this Region. Public
        extensions are available for use by all CloudFormation users. For more information about publishing extensions,
        see Publishing extensions to make them available for public use in the CloudFormation Command Line Interface
        (CLI) User Guide. To publish an extension, you must be registered as a publisher with CloudFormation. For more
        information, see RegisterPublisher.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=PublishType"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionPublishTypeRequest | ActionPublishTypeRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=publish_type_error_mapper,
            request_options=request_options,
        )

    def record_handler_progress(
        self,
        body: ActionRecordHandlerProgressRequest | ActionRecordHandlerProgressRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RecordHandlerProgressErrorBody]:
        """Reports progress of a resource handler to CloudFormation. Reserved for use by the CloudFormation CLI. Don't
        use this API in your code.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=RecordHandlerProgress"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionRecordHandlerProgressRequest | ActionRecordHandlerProgressRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=record_handler_progress_error_mapper,
            request_options=request_options,
        )

    def register_publisher(
        self,
        body: ActionRegisterPublisherRequest | ActionRegisterPublisherRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RegisterPublisherErrorBody]:
        """Registers your account as a publisher of public extensions in the CloudFormation registry. Public extensions
        are available for use by all CloudFormation users. This publisher ID applies to your account in all Amazon Web
        Services Regions. For information about requirements for registering as a public extension publisher, see
        Prerequisite: Registering your account to publish CloudFormation extensions in the CloudFormation Command Line
        Interface (CLI) User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=RegisterPublisher"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionRegisterPublisherRequest | ActionRegisterPublisherRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=register_publisher_error_mapper,
            request_options=request_options,
        )

    def rollback_stack(
        self,
        body: ActionRollbackStackRequest | ActionRollbackStackRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RollbackStackErrorBody]:
        """When specifying RollbackStack, you preserve the state of previously provisioned resources when an operation
        fails. You can check the status of the stack through the DescribeStacks operation. Rolls back the specified
        stack to the last known stable state from CREATE_FAILED or UPDATE_FAILED stack statuses. This operation will
        delete a stack if it doesn't contain a last known stable state. A last known stable state includes any status in
        a *_COMPLETE. This includes the following stack statuses. CREATE_COMPLETE UPDATE_COMPLETE
        UPDATE_ROLLBACK_COMPLETE IMPORT_COMPLETE IMPORT_ROLLBACK_COMPLETE

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=RollbackStack"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionRollbackStackRequest | ActionRollbackStackRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=rollback_stack_error_mapper,
            request_options=request_options,
        )

    def set_stack_policy(
        self,
        body: ActionSetStackPolicyRequest | ActionSetStackPolicyRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Sets a stack policy for a specified stack.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=SetStackPolicy"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionSetStackPolicyRequest | ActionSetStackPolicyRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def set_type_configuration(
        self,
        body: ActionSetTypeConfigurationRequest | ActionSetTypeConfigurationRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, SetTypeConfigurationErrorBody]:
        """Specifies the configuration data for a CloudFormation extension, such as a resource or Hook, in the given
        account and Region. For more information, see Edit configuration data for extensions in your account in the
        CloudFormation User Guide. To view the current configuration data for an extension, refer to the
        ConfigurationSchema element of DescribeType. It's strongly recommended that you use dynamic references to
        restrict sensitive configuration definitions, such as third-party credentials. For more information, see Specify
        values stored in other services using dynamic references in the CloudFormation User Guide. For more information
        about setting the configuration data for resource types, see Defining the account-level configuration of an
        extension in the CloudFormation Command Line Interface (CLI) User Guide. For more information about setting the
        configuration data for Hooks, see the CloudFormation Hooks User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=SetTypeConfiguration"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionSetTypeConfigurationRequest | ActionSetTypeConfigurationRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=set_type_configuration_error_mapper,
            request_options=request_options,
        )

    def set_type_default_version(
        self,
        body: ActionSetTypeDefaultVersionRequest | ActionSetTypeDefaultVersionRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, SetTypeDefaultVersionErrorBody]:
        """Specify the default version of an extension. The default version of an extension will be used in
        CloudFormation operations.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=SetTypeDefaultVersion"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionSetTypeDefaultVersionRequest | ActionSetTypeDefaultVersionRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=set_type_default_version_error_mapper,
            request_options=request_options,
        )

    def signal_resource(
        self,
        body: ActionSignalResourceRequest | ActionSignalResourceRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Sends a signal to the specified resource with a success or failure status. You can use the SignalResource
        operation in conjunction with a creation policy or update policy. CloudFormation doesn't proceed with a stack
        creation or update until resources receive the required number of signals or the timeout period is exceeded. The
        SignalResource operation is useful in cases where you want to send signals from anywhere other than an Amazon
        EC2 instance.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=SignalResource"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionSignalResourceRequest | ActionSignalResourceRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def update_termination_protection(
        self,
        body: ActionUpdateTerminationProtectionRequest | ActionUpdateTerminationProtectionRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Updates termination protection for the specified stack. If a user attempts to delete a stack with termination
        protection enabled, the operation fails and the stack remains unchanged. For more information, see Protect a
        CloudFormation stack from being deleted in the CloudFormation User Guide. For nested stacks, termination
        protection is set on the root stack and can't be changed directly on the nested stack.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=UpdateTerminationProtection"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionUpdateTerminationProtectionRequest | ActionUpdateTerminationProtectionRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncOperationsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def activate_organizations_access(
        self,
        body: ActionActivateOrganizationsAccessRequest | ActionActivateOrganizationsAccessRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ActivateOrganizationsAccessErrorBody]:
        """Activate trusted access with Organizations. With trusted access between StackSets and Organizations
        activated, the management account has permissions to create and manage StackSets for your organization.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ActivateOrganizationsAccess"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionActivateOrganizationsAccessRequest | ActionActivateOrganizationsAccessRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=activate_organizations_access_error_mapper,
            request_options=request_options,
        )

    async def activate_type(
        self,
        body: ActionActivateTypeRequest | ActionActivateTypeRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ActivateTypeErrorBody]:
        """Activates a public third-party extension, such as a resource or module, to make it available for use in stack
        templates in your current account and Region. It can also create CloudFormation Hooks, which allow you to
        evaluate resource configurations before CloudFormation provisions them. Hooks integrate with both CloudFormation
        and Cloud Control API operations. After you activate an extension, you can use SetTypeConfiguration to set
        specific properties for the extension. To see which extensions have been activated, use ListTypes. To see
        configuration details for an extension, use DescribeType. For more information, see Activate a third-party
        public extension in your account in the CloudFormation User Guide. For information about creating Hooks, see the
        CloudFormation Hooks User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ActivateType"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionActivateTypeRequest | ActionActivateTypeRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=activate_type_error_mapper,
            request_options=request_options,
        )

    async def batch_describe_type_configurations(
        self,
        body: ActionBatchDescribeTypeConfigurationsRequest | ActionBatchDescribeTypeConfigurationsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, BatchDescribeTypeConfigurationsErrorBody]:
        """Returns configuration data for the specified CloudFormation extensions, from the CloudFormation registry in
        your current account and Region. For more information, see Edit configuration data for extensions in your
        account in the CloudFormation User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=BatchDescribeTypeConfigurations"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionBatchDescribeTypeConfigurationsRequest | ActionBatchDescribeTypeConfigurationsRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=batch_describe_type_configurations_error_mapper,
            request_options=request_options,
        )

    async def cancel_update_stack(
        self,
        body: ActionCancelUpdateStackRequest | ActionCancelUpdateStackRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CancelUpdateStackErrorBody]:
        """Cancels an update on the specified stack. If the call completes successfully, the stack rolls back the update
        and reverts to the previous stack configuration. You can cancel only stacks that are in the UPDATE_IN_PROGRESS
        state.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CancelUpdateStack"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionCancelUpdateStackRequest | ActionCancelUpdateStackRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=cancel_update_stack_error_mapper,
            request_options=request_options,
        )

    async def continue_update_rollback(
        self,
        body: ActionContinueUpdateRollbackRequest | ActionContinueUpdateRollbackRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ContinueUpdateRollbackErrorBody]:
        """Continues rolling back a stack from UPDATE_ROLLBACK_FAILED to UPDATE_ROLLBACK_COMPLETE state. Depending on
        the cause of the failure, you can manually fix the error and continue the rollback. By continuing the rollback,
        you can return your stack to a working state (the UPDATE_ROLLBACK_COMPLETE state) and then try to update the
        stack again. A stack enters the UPDATE_ROLLBACK_FAILED state when CloudFormation can't roll back all changes
        after a failed stack update. For example, this might occur when a stack attempts to roll back to an old database
        that was deleted outside of CloudFormation. Because CloudFormation doesn't know the instance was deleted, it
        assumes the instance still exists and attempts to roll back to it, causing the update rollback to fail. For more
        information, see Continue rolling back an update in the CloudFormation User Guide. For information for
        troubleshooting a failed update rollback, see Update rollback failed. ForceRollback and ResourcesToSkip are
        mutually exclusive. For details, see ContinueUpdateRollbackInput$ForceRollback.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ContinueUpdateRollback"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionContinueUpdateRollbackRequest | ActionContinueUpdateRollbackRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=continue_update_rollback_error_mapper,
            request_options=request_options,
        )

    async def deactivate_organizations_access(
        self,
        body: ActionDeactivateOrganizationsAccessRequest | ActionDeactivateOrganizationsAccessRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeactivateOrganizationsAccessErrorBody]:
        """Deactivates trusted access with Organizations. If trusted access is deactivated, the management account does
        not have permissions to create and manage service-managed StackSets for your organization.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeactivateOrganizationsAccess"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDeactivateOrganizationsAccessRequest | ActionDeactivateOrganizationsAccessRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=deactivate_organizations_access_error_mapper,
            request_options=request_options,
        )

    async def deactivate_type(
        self,
        body: ActionDeactivateTypeRequest | ActionDeactivateTypeRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeactivateTypeErrorBody]:
        """Deactivates a public third-party extension, such as a resource or module, or a CloudFormation Hook when you
        no longer use it. Deactivating an extension deletes the configuration details that are associated with it. To
        temporarily disable a CloudFormation Hook instead, you can use SetTypeConfiguration. Once deactivated, an
        extension can't be used in any CloudFormation operation. This includes stack update operations where the stack
        template includes the extension, even if no updates are being made to the extension. In addition, deactivated
        extensions aren't automatically updated if a new version of the extension is released. To see which extensions
        are currently activated, use ListTypes.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeactivateType"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDeactivateTypeRequest | ActionDeactivateTypeRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=deactivate_type_error_mapper,
            request_options=request_options,
        )

    async def describe_account_limits(
        self,
        body: ActionDescribeAccountLimitsRequest | ActionDescribeAccountLimitsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Retrieves your account's CloudFormation limits, such as the maximum number of stacks that you can create in
        your account. For more information about account limits, see Understand CloudFormation quotas in the
        CloudFormation User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeAccountLimits"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeAccountLimitsRequest | ActionDescribeAccountLimitsRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def describe_change_set_hooks(
        self,
        body: ActionDescribeChangeSetHooksRequest | ActionDescribeChangeSetHooksRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeChangeSetHooksErrorBody]:
        """Returns Hook-related information for the change set and a list of changes that CloudFormation makes when you
        run the change set.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeChangeSetHooks"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeChangeSetHooksRequest | ActionDescribeChangeSetHooksRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_change_set_hooks_error_mapper,
            request_options=request_options,
        )

    async def describe_events(
        self,
        body: ActionDescribeEventsRequest | ActionDescribeEventsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Returns CloudFormation events based on flexible query criteria. Groups events by operation ID, enabling you
        to focus on individual stack operations during deployment. An operation is any action performed on a stack,
        including stack lifecycle actions (Create, Update, Delete, Rollback), change set creation, nested stack
        creation, and automatic rollbacks triggered by failures. Each operation has a unique identifier (Operation ID)
        and represents a discrete change attempt on the stack. Returns different types of events including: Progress
        events - Status updates during stack operation execution. Validation errors - Failures from CloudFormation Early
        Validations. Provisioning errors - Resource creation and update failures. Hook invocation errors - Failures from
        CloudFormation Hook during stack operations. One of ChangeSetName, OperationId or StackName must be specified as
        input.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeEvents"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDescribeEventsRequest | ActionDescribeEventsRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def describe_organizations_access(
        self,
        body: ActionDescribeOrganizationsAccessRequest | ActionDescribeOrganizationsAccessRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeOrganizationsAccessErrorBody]:
        """Retrieves information about the account's OrganizationAccess status. This API can be called either by the
        management account or the delegated administrator by using the CallAs parameter. This API can also be called
        without the CallAs parameter by the management account.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeOrganizationsAccess"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeOrganizationsAccessRequest | ActionDescribeOrganizationsAccessRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_organizations_access_error_mapper,
            request_options=request_options,
        )

    async def describe_publisher(
        self,
        body: ActionDescribePublisherRequest | ActionDescribePublisherRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribePublisherErrorBody]:
        """Returns information about a CloudFormation extension publisher. If you don't supply a PublisherId, and you
        have registered as an extension publisher, DescribePublisher returns information about your own publisher
        account. For more information about registering as a publisher, see: RegisterPublisher Publishing extensions to
        make them available for public use in the CloudFormation Command Line Interface (CLI) User Guide

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribePublisher"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDescribePublisherRequest | ActionDescribePublisherRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_publisher_error_mapper,
            request_options=request_options,
        )

    async def describe_stack_drift_detection_status(
        self,
        body: ActionDescribeStackDriftDetectionStatusRequest | ActionDescribeStackDriftDetectionStatusRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Returns information about a stack drift detection operation. A stack drift detection operation detects
        whether a stack's actual configuration differs, or has drifted, from its expected configuration, as defined in
        the stack template and any values specified as template parameters. A stack is considered to have drifted if one
        or more of its resources have drifted. For more information about stack and resource drift, see Detect unmanaged
        configuration changes to stacks and resources with drift detection. Use DetectStackDrift to initiate a stack
        drift detection operation. DetectStackDrift returns a StackDriftDetectionId you can use to monitor the progress
        of the operation using DescribeStackDriftDetectionStatus. Once the drift detection operation has completed, use
        DescribeStackResourceDrifts to return drift information about the stack and its resources.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeStackDriftDetectionStatus"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    ActionDescribeStackDriftDetectionStatusRequest | ActionDescribeStackDriftDetectionStatusRequestDict
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def describe_stack_events(
        self,
        body: ActionDescribeStackEventsRequest | ActionDescribeStackEventsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Returns all stack related events for a specified stack in reverse chronological order. For more information
        about a stack's event history, see Understand CloudFormation stack creation events in the CloudFormation User
        Guide. You can list events for stacks that have failed to create or have been deleted by specifying the unique
        stack identifier (stack ID).

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeStackEvents"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeStackEventsRequest | ActionDescribeStackEventsRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def describe_stack_resource(
        self,
        body: ActionDescribeStackResourceRequest | ActionDescribeStackResourceRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Returns a description of the specified resource in the specified stack. For deleted stacks,
        DescribeStackResource returns resource information for up to 90 days after the stack has been deleted.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeStackResource"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeStackResourceRequest | ActionDescribeStackResourceRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def describe_stack_resource_drifts(
        self,
        body: ActionDescribeStackResourceDriftsRequest | ActionDescribeStackResourceDriftsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Returns drift information for the resources that have been checked for drift in the specified stack. This
        includes actual and expected configuration values for resources where CloudFormation detects configuration
        drift. For a given stack, there will be one StackResourceDrift for each stack resource that has been checked for
        drift. Resources that haven't yet been checked for drift aren't included. Resources that don't currently support
        drift detection aren't checked, and so not included. For a list of resources that support drift detection, see
        Resource type support for imports and drift detection. Use DetectStackResourceDrift to detect drift on
        individual resources, or DetectStackDrift to detect drift on all supported resources for a given stack.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeStackResourceDrifts"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeStackResourceDriftsRequest | ActionDescribeStackResourceDriftsRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def describe_type_registration(
        self,
        body: ActionDescribeTypeRegistrationRequest | ActionDescribeTypeRegistrationRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeTypeRegistrationErrorBody]:
        """Returns information about an extension's registration, including its current status and type and version
        identifiers. When you initiate a registration request using RegisterType, you can then use
        DescribeTypeRegistration to monitor the progress of that registration request. Once the registration request has
        completed, use DescribeType to return detailed information about an extension.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeTypeRegistration"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeTypeRegistrationRequest | ActionDescribeTypeRegistrationRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_type_registration_error_mapper,
            request_options=request_options,
        )

    async def detect_stack_drift(
        self,
        body: ActionDetectStackDriftRequest | ActionDetectStackDriftRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Detects whether a stack's actual configuration differs, or has drifted, from its expected configuration, as
        defined in the stack template and any values specified as template parameters. For each resource in the stack
        that supports drift detection, CloudFormation compares the actual configuration of the resource with its
        expected template configuration. Only resource properties explicitly defined in the stack template are checked
        for drift. A stack is considered to have drifted if one or more of its resources differ from their expected
        template configurations. For more information, see Detect unmanaged configuration changes to stacks and
        resources with drift detection. Use DetectStackDrift to detect drift on all supported resources for a given
        stack, or DetectStackResourceDrift to detect drift on individual resources. For a list of stack resources that
        currently support drift detection, see Resource type support for imports and drift detection. DetectStackDrift
        can take up to several minutes, depending on the number of resources contained within the stack. Use
        DescribeStackDriftDetectionStatus to monitor the progress of a detect stack drift operation. Once the drift
        detection opera

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DetectStackDrift"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDetectStackDriftRequest | ActionDetectStackDriftRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def detect_stack_resource_drift(
        self,
        body: ActionDetectStackResourceDriftRequest | ActionDetectStackResourceDriftRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Returns information about whether a resource's actual configuration differs, or has drifted, from its
        expected configuration, as defined in the stack template and any values specified as template parameters. This
        information includes actual and expected property values for resources in which CloudFormation detects drift.
        Only resource properties explicitly defined in the stack template are checked for drift. For more information
        about stack and resource drift, see Detect unmanaged configuration changes to stacks and resources with drift
        detection. Use DetectStackResourceDrift to detect drift on individual resources, or DetectStackDrift to detect
        drift on all resources in a given stack that support drift detection. Resources that don't currently support
        drift detection can't be checked. For a list of resources that support drift detection, see Resource type
        support for imports and drift detection.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DetectStackResourceDrift"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDetectStackResourceDriftRequest | ActionDetectStackResourceDriftRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def detect_stack_set_drift(
        self,
        body: ActionDetectStackSetDriftRequest | ActionDetectStackSetDriftRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DetectStackSetDriftErrorBody]:
        """Detect drift on a StackSet. When CloudFormation performs drift detection on a StackSet, it performs drift
        detection on the stack associated with each stack instance in the StackSet. For more information, see Performing
        drift detection on CloudFormation StackSets. DetectStackSetDrift returns the OperationId of the StackSet drift
        detection operation. Use this operation id with DescribeStackSetOperation to monitor the progress of the drift
        detection operation. The drift detection operation may take some time, depending on the number of stack
        instances included in the StackSet, in addition to the number of resources included in each stack. Once the
        operation has completed, use the following actions to return drift information: Use DescribeStackSet to return
        detailed information about the stack set, including detailed information about the last completed drift
        operation performed on the StackSet. (Information about drift operations that are in progress isn't included.)
        Use ListStackInstances to return a list of stack instances belonging to the StackSet, including the drift status
        and last drift time checked of each instance. Use DescribeStackInstance to return detailed information about

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DetectStackSetDrift"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDetectStackSetDriftRequest | ActionDetectStackSetDriftRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=detect_stack_set_drift_error_mapper,
            request_options=request_options,
        )

    async def estimate_template_cost(
        self,
        body: ActionEstimateTemplateCostRequest | ActionEstimateTemplateCostRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Returns the estimated monthly cost of a template. The return value is an Amazon Web Services Simple Monthly
        Calculator URL with a query string that describes the resources required to run the template.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=EstimateTemplateCost"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionEstimateTemplateCostRequest | ActionEstimateTemplateCostRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def get_hook_result(
        self,
        body: ActionGetHookResultRequest | ActionGetHookResultRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetHookResultErrorBody]:
        """Retrieves detailed information and remediation guidance for a Hook invocation result. If the Hook uses a KMS
        key to encrypt annotations, callers of the GetHookResult operation must have kms:Decrypt permissions. For more
        information, see KMS key policy and permissions for encrypting CloudFormation Hooks results at rest in the
        CloudFormation Hooks User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=GetHookResult"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionGetHookResultRequest | ActionGetHookResultRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_hook_result_error_mapper,
            request_options=request_options,
        )

    async def get_stack_policy(
        self,
        body: ActionGetStackPolicyRequest | ActionGetStackPolicyRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Returns the stack policy for a specified stack. If a stack doesn't have a policy, a null value is returned.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=GetStackPolicy"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionGetStackPolicyRequest | ActionGetStackPolicyRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def get_template_summary(
        self,
        body: ActionGetTemplateSummaryRequest | ActionGetTemplateSummaryRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetTemplateSummaryErrorBody]:
        """Returns information about a new or existing template. The GetTemplateSummary action is useful for viewing
        parameter information, such as default parameter values and parameter types, before you create or update a stack
        or StackSet. You can use the GetTemplateSummary action when you submit a template, or you can get template
        information for a StackSet, or a running or deleted stack. For deleted stacks, GetTemplateSummary returns the
        template information for up to 90 days after the stack has been deleted. If the template doesn't exist, a
        ValidationError is returned.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=GetTemplateSummary"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionGetTemplateSummaryRequest | ActionGetTemplateSummaryRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_template_summary_error_mapper,
            request_options=request_options,
        )

    async def list_exports(
        self,
        body: ActionListExportsRequest | ActionListExportsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Lists all exported output values in the account and Region in which you call this action. Use this action to
        see the exported output values that you can import into other stacks. To import values, use the Fn::ImportValue
        function. For more information, see Get exported outputs from a deployed CloudFormation stack.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ListExports"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionListExportsRequest | ActionListExportsRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def list_hook_results(
        self,
        body: ActionListHookResultsRequest | ActionListHookResultsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListHookResultsErrorBody]:
        """Returns summaries of invoked Hooks. For more information, see View invocation summaries for CloudFormation
        Hooks in the CloudFormation Hooks User Guide. This operation supports the following parameter combinations: No
        parameters: Returns all Hook invocation summaries. TypeArn only: Returns summaries for a specific Hook. TypeArn
        and Status: Returns summaries for a specific Hook filtered by status. TargetId and TargetType: Returns summaries
        for a specific Hook invocation target.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ListHookResults"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionListHookResultsRequest | ActionListHookResultsRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_hook_results_error_mapper,
            request_options=request_options,
        )

    async def list_imports(
        self,
        body: ActionListImportsRequest | ActionListImportsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Lists all stacks that are importing an exported output value. To modify or remove an exported output value,
        first use this action to see which stacks are using it. To see the exported output values in your account, see
        ListExports. For more information about importing an exported output value, see the Fn::ImportValue function.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ListImports"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionListImportsRequest | ActionListImportsRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def list_resource_scan_related_resources(
        self,
        body: ActionListResourceScanRelatedResourcesRequest | ActionListResourceScanRelatedResourcesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListResourceScanRelatedResourcesErrorBody]:
        """Lists the related resources for a list of resources from a resource scan. The response indicates whether each
        returned resource is already managed by CloudFormation.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ListResourceScanRelatedResources"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    ActionListResourceScanRelatedResourcesRequest | ActionListResourceScanRelatedResourcesRequestDict
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_resource_scan_related_resources_error_mapper,
            request_options=request_options,
        )

    async def list_resource_scan_resources(
        self,
        body: ActionListResourceScanResourcesRequest | ActionListResourceScanResourcesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListResourceScanResourcesErrorBody]:
        """Lists the resources from a resource scan. The results can be filtered by resource identifier, resource type
        prefix, tag key, and tag value. Only resources that match all specified filters are returned. The response
        indicates whether each returned resource is already managed by CloudFormation.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ListResourceScanResources"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionListResourceScanResourcesRequest | ActionListResourceScanResourcesRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_resource_scan_resources_error_mapper,
            request_options=request_options,
        )

    async def list_stack_instance_resource_drifts(
        self,
        body: ActionListStackInstanceResourceDriftsRequest | ActionListStackInstanceResourceDriftsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListStackInstanceResourceDriftsErrorBody]:
        """Returns drift information for resources in a stack instance. ListStackInstanceResourceDrifts returns drift
        information for the most recent drift detection operation. If an operation is in progress, it may only return
        partial results.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ListStackInstanceResourceDrifts"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionListStackInstanceResourceDriftsRequest | ActionListStackInstanceResourceDriftsRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_stack_instance_resource_drifts_error_mapper,
            request_options=request_options,
        )

    async def list_stack_refactor_actions(
        self,
        body: ActionListStackRefactorActionsRequest | ActionListStackRefactorActionsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Lists the stack refactor actions that will be taken after calling the ExecuteStackRefactor action.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ListStackRefactorActions"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionListStackRefactorActionsRequest | ActionListStackRefactorActionsRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def list_stack_set_auto_deployment_targets(
        self,
        body: ActionListStackSetAutoDeploymentTargetsRequest | ActionListStackSetAutoDeploymentTargetsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListStackSetAutoDeploymentTargetsErrorBody]:
        """Returns summary information about deployment targets for a StackSet.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ListStackSetAutoDeploymentTargets"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    ActionListStackSetAutoDeploymentTargetsRequest | ActionListStackSetAutoDeploymentTargetsRequestDict
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_stack_set_auto_deployment_targets_error_mapper,
            request_options=request_options,
        )

    async def list_stack_set_operation_results(
        self,
        body: ActionListStackSetOperationResultsRequest | ActionListStackSetOperationResultsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListStackSetOperationResultsErrorBody]:
        """Returns summary information about the results of a StackSet operation. This API provides eventually
        consistent reads meaning it may take some time but will eventually return the most up-to-date data.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ListStackSetOperationResults"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionListStackSetOperationResultsRequest | ActionListStackSetOperationResultsRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_stack_set_operation_results_error_mapper,
            request_options=request_options,
        )

    async def list_type_registrations(
        self,
        body: ActionListTypeRegistrationsRequest | ActionListTypeRegistrationsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListTypeRegistrationsErrorBody]:
        """Returns a list of registration tokens for the specified extension(s).

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ListTypeRegistrations"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionListTypeRegistrationsRequest | ActionListTypeRegistrationsRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_type_registrations_error_mapper,
            request_options=request_options,
        )

    async def list_type_versions(
        self,
        body: ActionListTypeVersionsRequest | ActionListTypeVersionsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListTypeVersionsErrorBody]:
        """Returns summary information about the versions of an extension.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ListTypeVersions"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionListTypeVersionsRequest | ActionListTypeVersionsRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_type_versions_error_mapper,
            request_options=request_options,
        )

    async def publish_type(
        self,
        body: ActionPublishTypeRequest | ActionPublishTypeRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, PublishTypeErrorBody]:
        """Publishes the specified extension to the CloudFormation registry as a public extension in this Region. Public
        extensions are available for use by all CloudFormation users. For more information about publishing extensions,
        see Publishing extensions to make them available for public use in the CloudFormation Command Line Interface
        (CLI) User Guide. To publish an extension, you must be registered as a publisher with CloudFormation. For more
        information, see RegisterPublisher.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=PublishType"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionPublishTypeRequest | ActionPublishTypeRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=publish_type_error_mapper,
            request_options=request_options,
        )

    async def record_handler_progress(
        self,
        body: ActionRecordHandlerProgressRequest | ActionRecordHandlerProgressRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RecordHandlerProgressErrorBody]:
        """Reports progress of a resource handler to CloudFormation. Reserved for use by the CloudFormation CLI. Don't
        use this API in your code.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=RecordHandlerProgress"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionRecordHandlerProgressRequest | ActionRecordHandlerProgressRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=record_handler_progress_error_mapper,
            request_options=request_options,
        )

    async def register_publisher(
        self,
        body: ActionRegisterPublisherRequest | ActionRegisterPublisherRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RegisterPublisherErrorBody]:
        """Registers your account as a publisher of public extensions in the CloudFormation registry. Public extensions
        are available for use by all CloudFormation users. This publisher ID applies to your account in all Amazon Web
        Services Regions. For information about requirements for registering as a public extension publisher, see
        Prerequisite: Registering your account to publish CloudFormation extensions in the CloudFormation Command Line
        Interface (CLI) User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=RegisterPublisher"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionRegisterPublisherRequest | ActionRegisterPublisherRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=register_publisher_error_mapper,
            request_options=request_options,
        )

    async def rollback_stack(
        self,
        body: ActionRollbackStackRequest | ActionRollbackStackRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RollbackStackErrorBody]:
        """When specifying RollbackStack, you preserve the state of previously provisioned resources when an operation
        fails. You can check the status of the stack through the DescribeStacks operation. Rolls back the specified
        stack to the last known stable state from CREATE_FAILED or UPDATE_FAILED stack statuses. This operation will
        delete a stack if it doesn't contain a last known stable state. A last known stable state includes any status in
        a *_COMPLETE. This includes the following stack statuses. CREATE_COMPLETE UPDATE_COMPLETE
        UPDATE_ROLLBACK_COMPLETE IMPORT_COMPLETE IMPORT_ROLLBACK_COMPLETE

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=RollbackStack"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionRollbackStackRequest | ActionRollbackStackRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=rollback_stack_error_mapper,
            request_options=request_options,
        )

    async def set_stack_policy(
        self,
        body: ActionSetStackPolicyRequest | ActionSetStackPolicyRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Sets a stack policy for a specified stack.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=SetStackPolicy"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionSetStackPolicyRequest | ActionSetStackPolicyRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def set_type_configuration(
        self,
        body: ActionSetTypeConfigurationRequest | ActionSetTypeConfigurationRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, SetTypeConfigurationErrorBody]:
        """Specifies the configuration data for a CloudFormation extension, such as a resource or Hook, in the given
        account and Region. For more information, see Edit configuration data for extensions in your account in the
        CloudFormation User Guide. To view the current configuration data for an extension, refer to the
        ConfigurationSchema element of DescribeType. It's strongly recommended that you use dynamic references to
        restrict sensitive configuration definitions, such as third-party credentials. For more information, see Specify
        values stored in other services using dynamic references in the CloudFormation User Guide. For more information
        about setting the configuration data for resource types, see Defining the account-level configuration of an
        extension in the CloudFormation Command Line Interface (CLI) User Guide. For more information about setting the
        configuration data for Hooks, see the CloudFormation Hooks User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=SetTypeConfiguration"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionSetTypeConfigurationRequest | ActionSetTypeConfigurationRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=set_type_configuration_error_mapper,
            request_options=request_options,
        )

    async def set_type_default_version(
        self,
        body: ActionSetTypeDefaultVersionRequest | ActionSetTypeDefaultVersionRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, SetTypeDefaultVersionErrorBody]:
        """Specify the default version of an extension. The default version of an extension will be used in
        CloudFormation operations.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=SetTypeDefaultVersion"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionSetTypeDefaultVersionRequest | ActionSetTypeDefaultVersionRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=set_type_default_version_error_mapper,
            request_options=request_options,
        )

    async def signal_resource(
        self,
        body: ActionSignalResourceRequest | ActionSignalResourceRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Sends a signal to the specified resource with a success or failure status. You can use the SignalResource
        operation in conjunction with a creation policy or update policy. CloudFormation doesn't proceed with a stack
        creation or update until resources receive the required number of signals or the timeout period is exceeded. The
        SignalResource operation is useful in cases where you want to send signals from anywhere other than an Amazon
        EC2 instance.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=SignalResource"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionSignalResourceRequest | ActionSignalResourceRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def update_termination_protection(
        self,
        body: ActionUpdateTerminationProtectionRequest | ActionUpdateTerminationProtectionRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Updates termination protection for the specified stack. If a user attempts to delete a stack with termination
        protection enabled, the operation fails and the stack remains unchanged. For more information, see Protect a
        CloudFormation stack from being deleted in the CloudFormation User Guide. For nested stacks, termination
        protection is set on the root stack and can't be changed directly on the nested stack.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=UpdateTerminationProtection"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionUpdateTerminationProtectionRequest | ActionUpdateTerminationProtectionRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )
