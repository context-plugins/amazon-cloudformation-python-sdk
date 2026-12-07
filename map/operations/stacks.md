<!-- Generated file — do not edit; regenerated with the SDK. -->

# Stacks — operations

Accessor: `client.stacks` · Source: `amazon_cloudformation/apis/stacks.py` · 6 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.stacks.create_stack

- **Route**: `POST /?Action=CreateStack`
- **Auth**: `sigv4`
- **Signature**: `def create_stack(body: ActionCreateStackRequest | ActionCreateStackRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateStackErrorBody]`
- **Error**: `CreateStackErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionCreateStackRequest` | `amazon_cloudformation/models/action_create_stack_request.py` |
| `ActionCreateStackRequestDict` | `amazon_cloudformation/models/action_create_stack_request.py` |
| `CreateStackErrorBody` | `amazon_cloudformation/errors/create_stack_error.py` |

### client.stacks.delete_stack

- **Route**: `POST /?Action=DeleteStack`
- **Auth**: `sigv4`
- **Signature**: `def delete_stack(body: ActionDeleteStackRequest | ActionDeleteStackRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteStackErrorBody]`
- **Error**: `DeleteStackErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDeleteStackRequest` | `amazon_cloudformation/models/action_delete_stack_request.py` |
| `ActionDeleteStackRequestDict` | `amazon_cloudformation/models/action_delete_stack_request.py` |
| `DeleteStackErrorBody` | `amazon_cloudformation/errors/delete_stack_error.py` |

### client.stacks.describe_stacks

- **Route**: `POST /?Action=DescribeStacks`
- **Auth**: `sigv4`
- **Signature**: `def describe_stacks(body: ActionDescribeStacksRequest | ActionDescribeStacksRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeStacksRequest` | `amazon_cloudformation/models/action_describe_stacks_request.py` |
| `ActionDescribeStacksRequestDict` | `amazon_cloudformation/models/action_describe_stacks_request.py` |

### client.stacks.import_stacks_to_stack_set

- **Route**: `POST /?Action=ImportStacksToStackSet`
- **Auth**: `sigv4`
- **Signature**: `def import_stacks_to_stack_set(body: ActionImportStacksToStackSetRequest | ActionImportStacksToStackSetRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ImportStacksToStackSetErrorBody]`
- **Error**: `ImportStacksToStackSetErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 409, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionImportStacksToStackSetRequest` | `amazon_cloudformation/models/action_import_stacks_to_stack_set_request.py` |
| `ActionImportStacksToStackSetRequestDict` | `amazon_cloudformation/models/action_import_stacks_to_stack_set_request.py` |
| `ImportStacksToStackSetErrorBody` | `amazon_cloudformation/errors/import_stacks_to_stack_set_error.py` |

### client.stacks.list_stacks

- **Route**: `POST /?Action=ListStacks`
- **Auth**: `sigv4`
- **Signature**: `def list_stacks(body: ActionListStacksRequest | ActionListStacksRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionListStacksRequest` | `amazon_cloudformation/models/action_list_stacks_request.py` |
| `ActionListStacksRequestDict` | `amazon_cloudformation/models/action_list_stacks_request.py` |

### client.stacks.update_stack

- **Route**: `POST /?Action=UpdateStack`
- **Auth**: `sigv4`
- **Signature**: `def update_stack(body: ActionUpdateStackRequest | ActionUpdateStackRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateStackErrorBody]`
- **Error**: `UpdateStackErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionUpdateStackRequest` | `amazon_cloudformation/models/action_update_stack_request.py` |
| `ActionUpdateStackRequestDict` | `amazon_cloudformation/models/action_update_stack_request.py` |
| `UpdateStackErrorBody` | `amazon_cloudformation/errors/update_stack_error.py` |

