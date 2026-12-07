<!-- Generated file — do not edit; regenerated with the SDK. -->

# StackSetOperationApi — operations

Accessor: `client.stack_set_operation_api` · Source: `amazon_cloudformation/apis/stack_set_operation_api.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.stack_set_operation_api.describe_stack_set_operation

- **Route**: `POST /?Action=DescribeStackSetOperation`
- **Auth**: `sigv4`
- **Signature**: `def describe_stack_set_operation(body: ActionDescribeStackSetOperationRequest | ActionDescribeStackSetOperationRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeStackSetOperationErrorBody]`
- **Error**: `DescribeStackSetOperationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [404, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDescribeStackSetOperationRequest` | `amazon_cloudformation/models/action_describe_stack_set_operation_request.py` |
| `ActionDescribeStackSetOperationRequestDict` | `amazon_cloudformation/models/action_describe_stack_set_operation_request.py` |
| `DescribeStackSetOperationErrorBody` | `amazon_cloudformation/errors/describe_stack_set_operation_error.py` |

### client.stack_set_operation_api.list_stack_set_operations

- **Route**: `POST /?Action=ListStackSetOperations`
- **Auth**: `sigv4`
- **Signature**: `def list_stack_set_operations(body: ActionListStackSetOperationsRequest | ActionListStackSetOperationsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListStackSetOperationsErrorBody]`
- **Error**: `ListStackSetOperationsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [404, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionListStackSetOperationsRequest` | `amazon_cloudformation/models/action_list_stack_set_operations_request.py` |
| `ActionListStackSetOperationsRequestDict` | `amazon_cloudformation/models/action_list_stack_set_operations_request.py` |
| `ListStackSetOperationsErrorBody` | `amazon_cloudformation/errors/list_stack_set_operations_error.py` |

### client.stack_set_operation_api.stop_stack_set_operation

- **Route**: `POST /?Action=StopStackSetOperation`
- **Auth**: `sigv4`
- **Signature**: `def stop_stack_set_operation(body: ActionStopStackSetOperationRequest | ActionStopStackSetOperationRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, StopStackSetOperationErrorBody]`
- **Error**: `StopStackSetOperationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionStopStackSetOperationRequest` | `amazon_cloudformation/models/action_stop_stack_set_operation_request.py` |
| `ActionStopStackSetOperationRequestDict` | `amazon_cloudformation/models/action_stop_stack_set_operation_request.py` |
| `StopStackSetOperationErrorBody` | `amazon_cloudformation/errors/stop_stack_set_operation_error.py` |

