<!-- Generated file — do not edit; regenerated with the SDK. -->

# Operations — operations

Accessor: `client.operations` · Source: `amazon_cloudformation/apis/operations.py` · 44 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.operations.activate_organizations_access

- **Route**: `POST /?Action=ActivateOrganizationsAccess`
- **Auth**: `sigv4`
- **Signature**: `def activate_organizations_access(body: ActionActivateOrganizationsAccessRequest | ActionActivateOrganizationsAccessRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ActivateOrganizationsAccessErrorBody]`
- **Error**: `ActivateOrganizationsAccessErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionActivateOrganizationsAccessRequest` | `amazon_cloudformation/models/action_activate_organizations_access_request.py` |
| `ActionActivateOrganizationsAccessRequestDict` | `amazon_cloudformation/models/action_activate_organizations_access_request.py` |
| `ActivateOrganizationsAccessErrorBody` | `amazon_cloudformation/errors/activate_organizations_access_error.py` |

### client.operations.activate_type

- **Route**: `POST /?Action=ActivateType`
- **Auth**: `sigv4`
- **Signature**: `def activate_type(body: ActionActivateTypeRequest | ActionActivateTypeRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ActivateTypeErrorBody]`
- **Error**: `ActivateTypeErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionActivateTypeRequest` | `amazon_cloudformation/models/action_activate_type_request.py` |
| `ActionActivateTypeRequestDict` | `amazon_cloudformation/models/action_activate_type_request.py` |
| `ActivateTypeErrorBody` | `amazon_cloudformation/errors/activate_type_error.py` |

### client.operations.batch_describe_type_configurations

- **Route**: `POST /?Action=BatchDescribeTypeConfigurations`
- **Auth**: `sigv4`
- **Signature**: `def batch_describe_type_configurations(body: ActionBatchDescribeTypeConfigurationsRequest | ActionBatchDescribeTypeConfigurationsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, BatchDescribeTypeConfigurationsErrorBody]`
- **Error**: `BatchDescribeTypeConfigurationsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionBatchDescribeTypeConfigurationsRequest` | `amazon_cloudformation/models/action_batch_describe_type_configurations_request.py` |
| `ActionBatchDescribeTypeConfigurationsRequestDict` | `amazon_cloudformation/models/action_batch_describe_type_configurations_request.py` |
| `BatchDescribeTypeConfigurationsErrorBody` | `amazon_cloudformation/errors/batch_describe_type_configurations_error.py` |

### client.operations.cancel_update_stack

- **Route**: `POST /?Action=CancelUpdateStack`
- **Auth**: `sigv4`
- **Signature**: `def cancel_update_stack(body: ActionCancelUpdateStackRequest | ActionCancelUpdateStackRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CancelUpdateStackErrorBody]`
- **Error**: `CancelUpdateStackErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionCancelUpdateStackRequest` | `amazon_cloudformation/models/action_cancel_update_stack_request.py` |
| `ActionCancelUpdateStackRequestDict` | `amazon_cloudformation/models/action_cancel_update_stack_request.py` |
| `CancelUpdateStackErrorBody` | `amazon_cloudformation/errors/cancel_update_stack_error.py` |

### client.operations.continue_update_rollback

- **Route**: `POST /?Action=ContinueUpdateRollback`
- **Auth**: `sigv4`
- **Signature**: `def continue_update_rollback(body: ActionContinueUpdateRollbackRequest | ActionContinueUpdateRollbackRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ContinueUpdateRollbackErrorBody]`
- **Error**: `ContinueUpdateRollbackErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionContinueUpdateRollbackRequest` | `amazon_cloudformation/models/action_continue_update_rollback_request.py` |
| `ActionContinueUpdateRollbackRequestDict` | `amazon_cloudformation/models/action_continue_update_rollback_request.py` |
| `ContinueUpdateRollbackErrorBody` | `amazon_cloudformation/errors/continue_update_rollback_error.py` |

### client.operations.deactivate_organizations_access

- **Route**: `POST /?Action=DeactivateOrganizationsAccess`
- **Auth**: `sigv4`
- **Signature**: `def deactivate_organizations_access(body: ActionDeactivateOrganizationsAccessRequest | ActionDeactivateOrganizationsAccessRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeactivateOrganizationsAccessErrorBody]`
- **Error**: `DeactivateOrganizationsAccessErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDeactivateOrganizationsAccessRequest` | `amazon_cloudformation/models/action_deactivate_organizations_access_request.py` |
| `ActionDeactivateOrganizationsAccessRequestDict` | `amazon_cloudformation/models/action_deactivate_organizations_access_request.py` |
| `DeactivateOrganizationsAccessErrorBody` | `amazon_cloudformation/errors/deactivate_organizations_access_error.py` |

### client.operations.deactivate_type

- **Route**: `POST /?Action=DeactivateType`
- **Auth**: `sigv4`
- **Signature**: `def deactivate_type(body: ActionDeactivateTypeRequest | ActionDeactivateTypeRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeactivateTypeErrorBody]`
- **Error**: `DeactivateTypeErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDeactivateTypeRequest` | `amazon_cloudformation/models/action_deactivate_type_request.py` |
| `ActionDeactivateTypeRequestDict` | `amazon_cloudformation/models/action_deactivate_type_request.py` |
| `DeactivateTypeErrorBody` | `amazon_cloudformation/errors/deactivate_type_error.py` |

### client.operations.describe_account_limits

- **Route**: `POST /?Action=DescribeAccountLimits`
- **Auth**: `sigv4`
- **Signature**: `def describe_account_limits(body: ActionDescribeAccountLimitsRequest | ActionDescribeAccountLimitsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeAccountLimitsRequest` | `amazon_cloudformation/models/action_describe_account_limits_request.py` |
| `ActionDescribeAccountLimitsRequestDict` | `amazon_cloudformation/models/action_describe_account_limits_request.py` |

### client.operations.describe_change_set_hooks

- **Route**: `POST /?Action=DescribeChangeSetHooks`
- **Auth**: `sigv4`
- **Signature**: `def describe_change_set_hooks(body: ActionDescribeChangeSetHooksRequest | ActionDescribeChangeSetHooksRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeChangeSetHooksErrorBody]`
- **Error**: `DescribeChangeSetHooksErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [404, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDescribeChangeSetHooksRequest` | `amazon_cloudformation/models/action_describe_change_set_hooks_request.py` |
| `ActionDescribeChangeSetHooksRequestDict` | `amazon_cloudformation/models/action_describe_change_set_hooks_request.py` |
| `DescribeChangeSetHooksErrorBody` | `amazon_cloudformation/errors/describe_change_set_hooks_error.py` |

### client.operations.describe_events

- **Route**: `POST /?Action=DescribeEvents`
- **Auth**: `sigv4`
- **Signature**: `def describe_events(body: ActionDescribeEventsRequest | ActionDescribeEventsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeEventsRequest` | `amazon_cloudformation/models/action_describe_events_request.py` |
| `ActionDescribeEventsRequestDict` | `amazon_cloudformation/models/action_describe_events_request.py` |

### client.operations.describe_organizations_access

- **Route**: `POST /?Action=DescribeOrganizationsAccess`
- **Auth**: `sigv4`
- **Signature**: `def describe_organizations_access(body: ActionDescribeOrganizationsAccessRequest | ActionDescribeOrganizationsAccessRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeOrganizationsAccessErrorBody]`
- **Error**: `DescribeOrganizationsAccessErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDescribeOrganizationsAccessRequest` | `amazon_cloudformation/models/action_describe_organizations_access_request.py` |
| `ActionDescribeOrganizationsAccessRequestDict` | `amazon_cloudformation/models/action_describe_organizations_access_request.py` |
| `DescribeOrganizationsAccessErrorBody` | `amazon_cloudformation/errors/describe_organizations_access_error.py` |

### client.operations.describe_publisher

- **Route**: `POST /?Action=DescribePublisher`
- **Auth**: `sigv4`
- **Signature**: `def describe_publisher(body: ActionDescribePublisherRequest | ActionDescribePublisherRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribePublisherErrorBody]`
- **Error**: `DescribePublisherErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDescribePublisherRequest` | `amazon_cloudformation/models/action_describe_publisher_request.py` |
| `ActionDescribePublisherRequestDict` | `amazon_cloudformation/models/action_describe_publisher_request.py` |
| `DescribePublisherErrorBody` | `amazon_cloudformation/errors/describe_publisher_error.py` |

### client.operations.describe_stack_drift_detection_status

- **Route**: `POST /?Action=DescribeStackDriftDetectionStatus`
- **Auth**: `sigv4`
- **Signature**: `def describe_stack_drift_detection_status(body: ActionDescribeStackDriftDetectionStatusRequest | ActionDescribeStackDriftDetectionStatusRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeStackDriftDetectionStatusRequest` | `amazon_cloudformation/models/action_describe_stack_drift_detection_status_request.py` |
| `ActionDescribeStackDriftDetectionStatusRequestDict` | `amazon_cloudformation/models/action_describe_stack_drift_detection_status_request.py` |

### client.operations.describe_stack_events

- **Route**: `POST /?Action=DescribeStackEvents`
- **Auth**: `sigv4`
- **Signature**: `def describe_stack_events(body: ActionDescribeStackEventsRequest | ActionDescribeStackEventsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeStackEventsRequest` | `amazon_cloudformation/models/action_describe_stack_events_request.py` |
| `ActionDescribeStackEventsRequestDict` | `amazon_cloudformation/models/action_describe_stack_events_request.py` |

### client.operations.describe_stack_resource

- **Route**: `POST /?Action=DescribeStackResource`
- **Auth**: `sigv4`
- **Signature**: `def describe_stack_resource(body: ActionDescribeStackResourceRequest | ActionDescribeStackResourceRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeStackResourceRequest` | `amazon_cloudformation/models/action_describe_stack_resource_request.py` |
| `ActionDescribeStackResourceRequestDict` | `amazon_cloudformation/models/action_describe_stack_resource_request.py` |

### client.operations.describe_stack_resource_drifts

- **Route**: `POST /?Action=DescribeStackResourceDrifts`
- **Auth**: `sigv4`
- **Signature**: `def describe_stack_resource_drifts(body: ActionDescribeStackResourceDriftsRequest | ActionDescribeStackResourceDriftsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeStackResourceDriftsRequest` | `amazon_cloudformation/models/action_describe_stack_resource_drifts_request.py` |
| `ActionDescribeStackResourceDriftsRequestDict` | `amazon_cloudformation/models/action_describe_stack_resource_drifts_request.py` |

### client.operations.describe_type_registration

- **Route**: `POST /?Action=DescribeTypeRegistration`
- **Auth**: `sigv4`
- **Signature**: `def describe_type_registration(body: ActionDescribeTypeRegistrationRequest | ActionDescribeTypeRegistrationRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeTypeRegistrationErrorBody]`
- **Error**: `DescribeTypeRegistrationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDescribeTypeRegistrationRequest` | `amazon_cloudformation/models/action_describe_type_registration_request.py` |
| `ActionDescribeTypeRegistrationRequestDict` | `amazon_cloudformation/models/action_describe_type_registration_request.py` |
| `DescribeTypeRegistrationErrorBody` | `amazon_cloudformation/errors/describe_type_registration_error.py` |

### client.operations.detect_stack_drift

- **Route**: `POST /?Action=DetectStackDrift`
- **Auth**: `sigv4`
- **Signature**: `def detect_stack_drift(body: ActionDetectStackDriftRequest | ActionDetectStackDriftRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDetectStackDriftRequest` | `amazon_cloudformation/models/action_detect_stack_drift_request.py` |
| `ActionDetectStackDriftRequestDict` | `amazon_cloudformation/models/action_detect_stack_drift_request.py` |

### client.operations.detect_stack_resource_drift

- **Route**: `POST /?Action=DetectStackResourceDrift`
- **Auth**: `sigv4`
- **Signature**: `def detect_stack_resource_drift(body: ActionDetectStackResourceDriftRequest | ActionDetectStackResourceDriftRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDetectStackResourceDriftRequest` | `amazon_cloudformation/models/action_detect_stack_resource_drift_request.py` |
| `ActionDetectStackResourceDriftRequestDict` | `amazon_cloudformation/models/action_detect_stack_resource_drift_request.py` |

### client.operations.detect_stack_set_drift

- **Route**: `POST /?Action=DetectStackSetDrift`
- **Auth**: `sigv4`
- **Signature**: `def detect_stack_set_drift(body: ActionDetectStackSetDriftRequest | ActionDetectStackSetDriftRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DetectStackSetDriftErrorBody]`
- **Error**: `DetectStackSetDriftErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 409, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDetectStackSetDriftRequest` | `amazon_cloudformation/models/action_detect_stack_set_drift_request.py` |
| `ActionDetectStackSetDriftRequestDict` | `amazon_cloudformation/models/action_detect_stack_set_drift_request.py` |
| `DetectStackSetDriftErrorBody` | `amazon_cloudformation/errors/detect_stack_set_drift_error.py` |

### client.operations.estimate_template_cost

- **Route**: `POST /?Action=EstimateTemplateCost`
- **Auth**: `sigv4`
- **Signature**: `def estimate_template_cost(body: ActionEstimateTemplateCostRequest | ActionEstimateTemplateCostRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionEstimateTemplateCostRequest` | `amazon_cloudformation/models/action_estimate_template_cost_request.py` |
| `ActionEstimateTemplateCostRequestDict` | `amazon_cloudformation/models/action_estimate_template_cost_request.py` |

### client.operations.get_hook_result

- **Route**: `POST /?Action=GetHookResult`
- **Auth**: `sigv4`
- **Signature**: `def get_hook_result(body: ActionGetHookResultRequest | ActionGetHookResultRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetHookResultErrorBody]`
- **Error**: `GetHookResultErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [404, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionGetHookResultRequest` | `amazon_cloudformation/models/action_get_hook_result_request.py` |
| `ActionGetHookResultRequestDict` | `amazon_cloudformation/models/action_get_hook_result_request.py` |
| `GetHookResultErrorBody` | `amazon_cloudformation/errors/get_hook_result_error.py` |

### client.operations.get_stack_policy

- **Route**: `POST /?Action=GetStackPolicy`
- **Auth**: `sigv4`
- **Signature**: `def get_stack_policy(body: ActionGetStackPolicyRequest | ActionGetStackPolicyRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionGetStackPolicyRequest` | `amazon_cloudformation/models/action_get_stack_policy_request.py` |
| `ActionGetStackPolicyRequestDict` | `amazon_cloudformation/models/action_get_stack_policy_request.py` |

### client.operations.get_template_summary

- **Route**: `POST /?Action=GetTemplateSummary`
- **Auth**: `sigv4`
- **Signature**: `def get_template_summary(body: ActionGetTemplateSummaryRequest | ActionGetTemplateSummaryRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetTemplateSummaryErrorBody]`
- **Error**: `GetTemplateSummaryErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [404, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionGetTemplateSummaryRequest` | `amazon_cloudformation/models/action_get_template_summary_request.py` |
| `ActionGetTemplateSummaryRequestDict` | `amazon_cloudformation/models/action_get_template_summary_request.py` |
| `GetTemplateSummaryErrorBody` | `amazon_cloudformation/errors/get_template_summary_error.py` |

### client.operations.list_exports

- **Route**: `POST /?Action=ListExports`
- **Auth**: `sigv4`
- **Signature**: `def list_exports(body: ActionListExportsRequest | ActionListExportsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionListExportsRequest` | `amazon_cloudformation/models/action_list_exports_request.py` |
| `ActionListExportsRequestDict` | `amazon_cloudformation/models/action_list_exports_request.py` |

### client.operations.list_hook_results

- **Route**: `POST /?Action=ListHookResults`
- **Auth**: `sigv4`
- **Signature**: `def list_hook_results(body: ActionListHookResultsRequest | ActionListHookResultsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListHookResultsErrorBody]`
- **Error**: `ListHookResultsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [404, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionListHookResultsRequest` | `amazon_cloudformation/models/action_list_hook_results_request.py` |
| `ActionListHookResultsRequestDict` | `amazon_cloudformation/models/action_list_hook_results_request.py` |
| `ListHookResultsErrorBody` | `amazon_cloudformation/errors/list_hook_results_error.py` |

### client.operations.list_imports

- **Route**: `POST /?Action=ListImports`
- **Auth**: `sigv4`
- **Signature**: `def list_imports(body: ActionListImportsRequest | ActionListImportsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionListImportsRequest` | `amazon_cloudformation/models/action_list_imports_request.py` |
| `ActionListImportsRequestDict` | `amazon_cloudformation/models/action_list_imports_request.py` |

### client.operations.list_resource_scan_related_resources

- **Route**: `POST /?Action=ListResourceScanRelatedResources`
- **Auth**: `sigv4`
- **Signature**: `def list_resource_scan_related_resources(body: ActionListResourceScanRelatedResourcesRequest | ActionListResourceScanRelatedResourcesRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListResourceScanRelatedResourcesErrorBody]`
- **Error**: `ListResourceScanRelatedResourcesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionListResourceScanRelatedResourcesRequest` | `amazon_cloudformation/models/action_list_resource_scan_related_resources_request.py` |
| `ActionListResourceScanRelatedResourcesRequestDict` | `amazon_cloudformation/models/action_list_resource_scan_related_resources_request.py` |
| `ListResourceScanRelatedResourcesErrorBody` | `amazon_cloudformation/errors/list_resource_scan_related_resources_error.py` |

### client.operations.list_resource_scan_resources

- **Route**: `POST /?Action=ListResourceScanResources`
- **Auth**: `sigv4`
- **Signature**: `def list_resource_scan_resources(body: ActionListResourceScanResourcesRequest | ActionListResourceScanResourcesRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListResourceScanResourcesErrorBody]`
- **Error**: `ListResourceScanResourcesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionListResourceScanResourcesRequest` | `amazon_cloudformation/models/action_list_resource_scan_resources_request.py` |
| `ActionListResourceScanResourcesRequestDict` | `amazon_cloudformation/models/action_list_resource_scan_resources_request.py` |
| `ListResourceScanResourcesErrorBody` | `amazon_cloudformation/errors/list_resource_scan_resources_error.py` |

### client.operations.list_stack_instance_resource_drifts

- **Route**: `POST /?Action=ListStackInstanceResourceDrifts`
- **Auth**: `sigv4`
- **Signature**: `def list_stack_instance_resource_drifts(body: ActionListStackInstanceResourceDriftsRequest | ActionListStackInstanceResourceDriftsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListStackInstanceResourceDriftsErrorBody]`
- **Error**: `ListStackInstanceResourceDriftsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [404, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionListStackInstanceResourceDriftsRequest` | `amazon_cloudformation/models/action_list_stack_instance_resource_drifts_request.py` |
| `ActionListStackInstanceResourceDriftsRequestDict` | `amazon_cloudformation/models/action_list_stack_instance_resource_drifts_request.py` |
| `ListStackInstanceResourceDriftsErrorBody` | `amazon_cloudformation/errors/list_stack_instance_resource_drifts_error.py` |

### client.operations.list_stack_refactor_actions

- **Route**: `POST /?Action=ListStackRefactorActions`
- **Auth**: `sigv4`
- **Signature**: `def list_stack_refactor_actions(body: ActionListStackRefactorActionsRequest | ActionListStackRefactorActionsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionListStackRefactorActionsRequest` | `amazon_cloudformation/models/action_list_stack_refactor_actions_request.py` |
| `ActionListStackRefactorActionsRequestDict` | `amazon_cloudformation/models/action_list_stack_refactor_actions_request.py` |

### client.operations.list_stack_set_auto_deployment_targets

- **Route**: `POST /?Action=ListStackSetAutoDeploymentTargets`
- **Auth**: `sigv4`
- **Signature**: `def list_stack_set_auto_deployment_targets(body: ActionListStackSetAutoDeploymentTargetsRequest | ActionListStackSetAutoDeploymentTargetsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListStackSetAutoDeploymentTargetsErrorBody]`
- **Error**: `ListStackSetAutoDeploymentTargetsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [404, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionListStackSetAutoDeploymentTargetsRequest` | `amazon_cloudformation/models/action_list_stack_set_auto_deployment_targets_request.py` |
| `ActionListStackSetAutoDeploymentTargetsRequestDict` | `amazon_cloudformation/models/action_list_stack_set_auto_deployment_targets_request.py` |
| `ListStackSetAutoDeploymentTargetsErrorBody` | `amazon_cloudformation/errors/list_stack_set_auto_deployment_targets_error.py` |

### client.operations.list_stack_set_operation_results

- **Route**: `POST /?Action=ListStackSetOperationResults`
- **Auth**: `sigv4`
- **Signature**: `def list_stack_set_operation_results(body: ActionListStackSetOperationResultsRequest | ActionListStackSetOperationResultsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListStackSetOperationResultsErrorBody]`
- **Error**: `ListStackSetOperationResultsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [404, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionListStackSetOperationResultsRequest` | `amazon_cloudformation/models/action_list_stack_set_operation_results_request.py` |
| `ActionListStackSetOperationResultsRequestDict` | `amazon_cloudformation/models/action_list_stack_set_operation_results_request.py` |
| `ListStackSetOperationResultsErrorBody` | `amazon_cloudformation/errors/list_stack_set_operation_results_error.py` |

### client.operations.list_type_registrations

- **Route**: `POST /?Action=ListTypeRegistrations`
- **Auth**: `sigv4`
- **Signature**: `def list_type_registrations(body: ActionListTypeRegistrationsRequest | ActionListTypeRegistrationsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListTypeRegistrationsErrorBody]`
- **Error**: `ListTypeRegistrationsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionListTypeRegistrationsRequest` | `amazon_cloudformation/models/action_list_type_registrations_request.py` |
| `ActionListTypeRegistrationsRequestDict` | `amazon_cloudformation/models/action_list_type_registrations_request.py` |
| `ListTypeRegistrationsErrorBody` | `amazon_cloudformation/errors/list_type_registrations_error.py` |

### client.operations.list_type_versions

- **Route**: `POST /?Action=ListTypeVersions`
- **Auth**: `sigv4`
- **Signature**: `def list_type_versions(body: ActionListTypeVersionsRequest | ActionListTypeVersionsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListTypeVersionsErrorBody]`
- **Error**: `ListTypeVersionsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionListTypeVersionsRequest` | `amazon_cloudformation/models/action_list_type_versions_request.py` |
| `ActionListTypeVersionsRequestDict` | `amazon_cloudformation/models/action_list_type_versions_request.py` |
| `ListTypeVersionsErrorBody` | `amazon_cloudformation/errors/list_type_versions_error.py` |

### client.operations.publish_type

- **Route**: `POST /?Action=PublishType`
- **Auth**: `sigv4`
- **Signature**: `def publish_type(body: ActionPublishTypeRequest | ActionPublishTypeRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, PublishTypeErrorBody]`
- **Error**: `PublishTypeErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionPublishTypeRequest` | `amazon_cloudformation/models/action_publish_type_request.py` |
| `ActionPublishTypeRequestDict` | `amazon_cloudformation/models/action_publish_type_request.py` |
| `PublishTypeErrorBody` | `amazon_cloudformation/errors/publish_type_error.py` |

### client.operations.record_handler_progress

- **Route**: `POST /?Action=RecordHandlerProgress`
- **Auth**: `sigv4`
- **Signature**: `def record_handler_progress(body: ActionRecordHandlerProgressRequest | ActionRecordHandlerProgressRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RecordHandlerProgressErrorBody]`
- **Error**: `RecordHandlerProgressErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionRecordHandlerProgressRequest` | `amazon_cloudformation/models/action_record_handler_progress_request.py` |
| `ActionRecordHandlerProgressRequestDict` | `amazon_cloudformation/models/action_record_handler_progress_request.py` |
| `RecordHandlerProgressErrorBody` | `amazon_cloudformation/errors/record_handler_progress_error.py` |

### client.operations.register_publisher

- **Route**: `POST /?Action=RegisterPublisher`
- **Auth**: `sigv4`
- **Signature**: `def register_publisher(body: ActionRegisterPublisherRequest | ActionRegisterPublisherRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RegisterPublisherErrorBody]`
- **Error**: `RegisterPublisherErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionRegisterPublisherRequest` | `amazon_cloudformation/models/action_register_publisher_request.py` |
| `ActionRegisterPublisherRequestDict` | `amazon_cloudformation/models/action_register_publisher_request.py` |
| `RegisterPublisherErrorBody` | `amazon_cloudformation/errors/register_publisher_error.py` |

### client.operations.rollback_stack

- **Route**: `POST /?Action=RollbackStack`
- **Auth**: `sigv4`
- **Signature**: `def rollback_stack(body: ActionRollbackStackRequest | ActionRollbackStackRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RollbackStackErrorBody]`
- **Error**: `RollbackStackErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionRollbackStackRequest` | `amazon_cloudformation/models/action_rollback_stack_request.py` |
| `ActionRollbackStackRequestDict` | `amazon_cloudformation/models/action_rollback_stack_request.py` |
| `RollbackStackErrorBody` | `amazon_cloudformation/errors/rollback_stack_error.py` |

### client.operations.set_stack_policy

- **Route**: `POST /?Action=SetStackPolicy`
- **Auth**: `sigv4`
- **Signature**: `def set_stack_policy(body: ActionSetStackPolicyRequest | ActionSetStackPolicyRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionSetStackPolicyRequest` | `amazon_cloudformation/models/action_set_stack_policy_request.py` |
| `ActionSetStackPolicyRequestDict` | `amazon_cloudformation/models/action_set_stack_policy_request.py` |

### client.operations.set_type_configuration

- **Route**: `POST /?Action=SetTypeConfiguration`
- **Auth**: `sigv4`
- **Signature**: `def set_type_configuration(body: ActionSetTypeConfigurationRequest | ActionSetTypeConfigurationRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, SetTypeConfigurationErrorBody]`
- **Error**: `SetTypeConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionSetTypeConfigurationRequest` | `amazon_cloudformation/models/action_set_type_configuration_request.py` |
| `ActionSetTypeConfigurationRequestDict` | `amazon_cloudformation/models/action_set_type_configuration_request.py` |
| `SetTypeConfigurationErrorBody` | `amazon_cloudformation/errors/set_type_configuration_error.py` |

### client.operations.set_type_default_version

- **Route**: `POST /?Action=SetTypeDefaultVersion`
- **Auth**: `sigv4`
- **Signature**: `def set_type_default_version(body: ActionSetTypeDefaultVersionRequest | ActionSetTypeDefaultVersionRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, SetTypeDefaultVersionErrorBody]`
- **Error**: `SetTypeDefaultVersionErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionSetTypeDefaultVersionRequest` | `amazon_cloudformation/models/action_set_type_default_version_request.py` |
| `ActionSetTypeDefaultVersionRequestDict` | `amazon_cloudformation/models/action_set_type_default_version_request.py` |
| `SetTypeDefaultVersionErrorBody` | `amazon_cloudformation/errors/set_type_default_version_error.py` |

### client.operations.signal_resource

- **Route**: `POST /?Action=SignalResource`
- **Auth**: `sigv4`
- **Signature**: `def signal_resource(body: ActionSignalResourceRequest | ActionSignalResourceRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionSignalResourceRequest` | `amazon_cloudformation/models/action_signal_resource_request.py` |
| `ActionSignalResourceRequestDict` | `amazon_cloudformation/models/action_signal_resource_request.py` |

### client.operations.update_termination_protection

- **Route**: `POST /?Action=UpdateTerminationProtection`
- **Auth**: `sigv4`
- **Signature**: `def update_termination_protection(body: ActionUpdateTerminationProtectionRequest | ActionUpdateTerminationProtectionRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionUpdateTerminationProtectionRequest` | `amazon_cloudformation/models/action_update_termination_protection_request.py` |
| `ActionUpdateTerminationProtectionRequestDict` | `amazon_cloudformation/models/action_update_termination_protection_request.py` |

