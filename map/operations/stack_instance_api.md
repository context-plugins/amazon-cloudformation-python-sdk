<!-- Generated file — do not edit; regenerated with the SDK. -->

# StackInstanceApi — operations

Accessor: `client.stack_instance_api` · Source: `amazon_cloudformation/apis/stack_instance_api.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.stack_instance_api.create_stack_instances

- **Route**: `POST /?Action=CreateStackInstances`
- **Auth**: `sigv4`
- **Signature**: `def create_stack_instances(body: ActionCreateStackInstancesRequest | ActionCreateStackInstancesRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateStackInstancesErrorBody]`
- **Error**: `CreateStackInstancesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 409, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionCreateStackInstancesRequest` | `amazon_cloudformation/models/action_create_stack_instances_request.py` |
| `ActionCreateStackInstancesRequestDict` | `amazon_cloudformation/models/action_create_stack_instances_request.py` |
| `CreateStackInstancesErrorBody` | `amazon_cloudformation/errors/create_stack_instances_error.py` |

### client.stack_instance_api.delete_stack_instances

- **Route**: `POST /?Action=DeleteStackInstances`
- **Auth**: `sigv4`
- **Signature**: `def delete_stack_instances(body: ActionDeleteStackInstancesRequest | ActionDeleteStackInstancesRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteStackInstancesErrorBody]`
- **Error**: `DeleteStackInstancesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 409, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDeleteStackInstancesRequest` | `amazon_cloudformation/models/action_delete_stack_instances_request.py` |
| `ActionDeleteStackInstancesRequestDict` | `amazon_cloudformation/models/action_delete_stack_instances_request.py` |
| `DeleteStackInstancesErrorBody` | `amazon_cloudformation/errors/delete_stack_instances_error.py` |

### client.stack_instance_api.describe_stack_instance

- **Route**: `POST /?Action=DescribeStackInstance`
- **Auth**: `sigv4`
- **Signature**: `def describe_stack_instance(body: ActionDescribeStackInstanceRequest | ActionDescribeStackInstanceRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeStackInstanceErrorBody]`
- **Error**: `DescribeStackInstanceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [404, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDescribeStackInstanceRequest` | `amazon_cloudformation/models/action_describe_stack_instance_request.py` |
| `ActionDescribeStackInstanceRequestDict` | `amazon_cloudformation/models/action_describe_stack_instance_request.py` |
| `DescribeStackInstanceErrorBody` | `amazon_cloudformation/errors/describe_stack_instance_error.py` |

### client.stack_instance_api.list_stack_instances

- **Route**: `POST /?Action=ListStackInstances`
- **Auth**: `sigv4`
- **Signature**: `def list_stack_instances(body: ActionListStackInstancesRequest | ActionListStackInstancesRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListStackInstancesErrorBody]`
- **Error**: `ListStackInstancesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [404, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionListStackInstancesRequest` | `amazon_cloudformation/models/action_list_stack_instances_request.py` |
| `ActionListStackInstancesRequestDict` | `amazon_cloudformation/models/action_list_stack_instances_request.py` |
| `ListStackInstancesErrorBody` | `amazon_cloudformation/errors/list_stack_instances_error.py` |

### client.stack_instance_api.update_stack_instances

- **Route**: `POST /?Action=UpdateStackInstances`
- **Auth**: `sigv4`
- **Signature**: `def update_stack_instances(body: ActionUpdateStackInstancesRequest | ActionUpdateStackInstancesRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateStackInstancesErrorBody]`
- **Error**: `UpdateStackInstancesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 409, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionUpdateStackInstancesRequest` | `amazon_cloudformation/models/action_update_stack_instances_request.py` |
| `ActionUpdateStackInstancesRequestDict` | `amazon_cloudformation/models/action_update_stack_instances_request.py` |
| `UpdateStackInstancesErrorBody` | `amazon_cloudformation/errors/update_stack_instances_error.py` |

