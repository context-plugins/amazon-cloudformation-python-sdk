<!-- Generated file — do not edit; regenerated with the SDK. -->

# StackRefactor — operations

Accessor: `client.stack_refactor` · Source: `amazon_cloudformation/apis/stack_refactor.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.stack_refactor.create_stack_refactor

- **Route**: `POST /?Action=CreateStackRefactor`
- **Auth**: `sigv4`
- **Signature**: `def create_stack_refactor(body: ActionCreateStackRefactorRequest | ActionCreateStackRefactorRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionCreateStackRefactorRequest` | `amazon_cloudformation/models/action_create_stack_refactor_request.py` |
| `ActionCreateStackRefactorRequestDict` | `amazon_cloudformation/models/action_create_stack_refactor_request.py` |

### client.stack_refactor.describe_stack_refactor

- **Route**: `POST /?Action=DescribeStackRefactor`
- **Auth**: `sigv4`
- **Signature**: `def describe_stack_refactor(body: ActionDescribeStackRefactorRequest | ActionDescribeStackRefactorRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeStackRefactorErrorBody]`
- **Error**: `DescribeStackRefactorErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [404, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDescribeStackRefactorRequest` | `amazon_cloudformation/models/action_describe_stack_refactor_request.py` |
| `ActionDescribeStackRefactorRequestDict` | `amazon_cloudformation/models/action_describe_stack_refactor_request.py` |
| `DescribeStackRefactorErrorBody` | `amazon_cloudformation/errors/describe_stack_refactor_error.py` |

### client.stack_refactor.execute_stack_refactor

- **Route**: `POST /?Action=ExecuteStackRefactor`
- **Auth**: `sigv4`
- **Signature**: `def execute_stack_refactor(body: ActionExecuteStackRefactorRequest | ActionExecuteStackRefactorRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionExecuteStackRefactorRequest` | `amazon_cloudformation/models/action_execute_stack_refactor_request.py` |
| `ActionExecuteStackRefactorRequestDict` | `amazon_cloudformation/models/action_execute_stack_refactor_request.py` |

### client.stack_refactor.list_stack_refactors

- **Route**: `POST /?Action=ListStackRefactors`
- **Auth**: `sigv4`
- **Signature**: `def list_stack_refactors(body: ActionListStackRefactorsRequest | ActionListStackRefactorsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionListStackRefactorsRequest` | `amazon_cloudformation/models/action_list_stack_refactors_request.py` |
| `ActionListStackRefactorsRequestDict` | `amazon_cloudformation/models/action_list_stack_refactors_request.py` |

