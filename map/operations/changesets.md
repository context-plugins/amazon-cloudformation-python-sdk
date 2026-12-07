<!-- Generated file — do not edit; regenerated with the SDK. -->

# Changesets — operations

Accessor: `client.changesets` · Source: `amazon_cloudformation/apis/changesets.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.changesets.create_change_set

- **Route**: `POST /?Action=CreateChangeSet`
- **Auth**: `sigv4`
- **Signature**: `def create_change_set(body: ActionCreateChangeSetRequest | ActionCreateChangeSetRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateChangeSetErrorBody]`
- **Error**: `CreateChangeSetErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionCreateChangeSetRequest` | `amazon_cloudformation/models/action_create_change_set_request.py` |
| `ActionCreateChangeSetRequestDict` | `amazon_cloudformation/models/action_create_change_set_request.py` |
| `CreateChangeSetErrorBody` | `amazon_cloudformation/errors/create_change_set_error.py` |

### client.changesets.delete_change_set

- **Route**: `POST /?Action=DeleteChangeSet`
- **Auth**: `sigv4`
- **Signature**: `def delete_change_set(body: ActionDeleteChangeSetRequest | ActionDeleteChangeSetRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteChangeSetErrorBody]`
- **Error**: `DeleteChangeSetErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDeleteChangeSetRequest` | `amazon_cloudformation/models/action_delete_change_set_request.py` |
| `ActionDeleteChangeSetRequestDict` | `amazon_cloudformation/models/action_delete_change_set_request.py` |
| `DeleteChangeSetErrorBody` | `amazon_cloudformation/errors/delete_change_set_error.py` |

### client.changesets.describe_change_set

- **Route**: `POST /?Action=DescribeChangeSet`
- **Auth**: `sigv4`
- **Signature**: `def describe_change_set(body: ActionDescribeChangeSetRequest | ActionDescribeChangeSetRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeChangeSetErrorBody]`
- **Error**: `DescribeChangeSetErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [404, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDescribeChangeSetRequest` | `amazon_cloudformation/models/action_describe_change_set_request.py` |
| `ActionDescribeChangeSetRequestDict` | `amazon_cloudformation/models/action_describe_change_set_request.py` |
| `DescribeChangeSetErrorBody` | `amazon_cloudformation/errors/describe_change_set_error.py` |

### client.changesets.execute_change_set

- **Route**: `POST /?Action=ExecuteChangeSet`
- **Auth**: `sigv4`
- **Signature**: `def execute_change_set(body: ActionExecuteChangeSetRequest | ActionExecuteChangeSetRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ExecuteChangeSetErrorBody]`
- **Error**: `ExecuteChangeSetErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionExecuteChangeSetRequest` | `amazon_cloudformation/models/action_execute_change_set_request.py` |
| `ActionExecuteChangeSetRequestDict` | `amazon_cloudformation/models/action_execute_change_set_request.py` |
| `ExecuteChangeSetErrorBody` | `amazon_cloudformation/errors/execute_change_set_error.py` |

### client.changesets.list_change_sets

- **Route**: `POST /?Action=ListChangeSets`
- **Auth**: `sigv4`
- **Signature**: `def list_change_sets(body: ActionListChangeSetsRequest | ActionListChangeSetsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionListChangeSetsRequest` | `amazon_cloudformation/models/action_list_change_sets_request.py` |
| `ActionListChangeSetsRequestDict` | `amazon_cloudformation/models/action_list_change_sets_request.py` |

