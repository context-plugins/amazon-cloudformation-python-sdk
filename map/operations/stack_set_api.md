<!-- Generated file — do not edit; regenerated with the SDK. -->

# StackSetApi — operations

Accessor: `client.stack_set_api` · Source: `amazon_cloudformation/apis/stack_set_api.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.stack_set_api.create_stack_set

- **Route**: `POST /?Action=CreateStackSet`
- **Auth**: `sigv4`
- **Signature**: `def create_stack_set(body: ActionCreateStackSetRequest | ActionCreateStackSetRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateStackSetErrorBody]`
- **Error**: `CreateStackSetErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 409, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionCreateStackSetRequest` | `amazon_cloudformation/models/action_create_stack_set_request.py` |
| `ActionCreateStackSetRequestDict` | `amazon_cloudformation/models/action_create_stack_set_request.py` |
| `CreateStackSetErrorBody` | `amazon_cloudformation/errors/create_stack_set_error.py` |

### client.stack_set_api.delete_stack_set

- **Route**: `POST /?Action=DeleteStackSet`
- **Auth**: `sigv4`
- **Signature**: `def delete_stack_set(body: ActionDeleteStackSetRequest | ActionDeleteStackSetRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteStackSetErrorBody]`
- **Error**: `DeleteStackSetErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [409, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDeleteStackSetRequest` | `amazon_cloudformation/models/action_delete_stack_set_request.py` |
| `ActionDeleteStackSetRequestDict` | `amazon_cloudformation/models/action_delete_stack_set_request.py` |
| `DeleteStackSetErrorBody` | `amazon_cloudformation/errors/delete_stack_set_error.py` |

### client.stack_set_api.describe_stack_set

- **Route**: `POST /?Action=DescribeStackSet`
- **Auth**: `sigv4`
- **Signature**: `def describe_stack_set(body: ActionDescribeStackSetRequest | ActionDescribeStackSetRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeStackSetErrorBody]`
- **Error**: `DescribeStackSetErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [404, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDescribeStackSetRequest` | `amazon_cloudformation/models/action_describe_stack_set_request.py` |
| `ActionDescribeStackSetRequestDict` | `amazon_cloudformation/models/action_describe_stack_set_request.py` |
| `DescribeStackSetErrorBody` | `amazon_cloudformation/errors/describe_stack_set_error.py` |

### client.stack_set_api.list_stack_sets

- **Route**: `POST /?Action=ListStackSets`
- **Auth**: `sigv4`
- **Signature**: `def list_stack_sets(body: ActionListStackSetsRequest | ActionListStackSetsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionListStackSetsRequest` | `amazon_cloudformation/models/action_list_stack_sets_request.py` |
| `ActionListStackSetsRequestDict` | `amazon_cloudformation/models/action_list_stack_sets_request.py` |

### client.stack_set_api.update_stack_set

- **Route**: `POST /?Action=UpdateStackSet`
- **Auth**: `sigv4`
- **Signature**: `def update_stack_set(body: ActionUpdateStackSetRequest | ActionUpdateStackSetRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateStackSetErrorBody]`
- **Error**: `UpdateStackSetErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 409, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionUpdateStackSetRequest` | `amazon_cloudformation/models/action_update_stack_set_request.py` |
| `ActionUpdateStackSetRequestDict` | `amazon_cloudformation/models/action_update_stack_set_request.py` |
| `UpdateStackSetErrorBody` | `amazon_cloudformation/errors/update_stack_set_error.py` |

