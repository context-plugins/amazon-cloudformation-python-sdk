<!-- Generated file — do not edit; regenerated with the SDK. -->

# Resources — operations

Accessor: `client.resources` · Source: `amazon_cloudformation/apis/resources.py` · 2 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.resources.describe_stack_resources

- **Route**: `POST /?Action=DescribeStackResources`
- **Auth**: `sigv4`
- **Signature**: `def describe_stack_resources(body: ActionDescribeStackResourcesRequest | ActionDescribeStackResourcesRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeStackResourcesRequest` | `amazon_cloudformation/models/action_describe_stack_resources_request.py` |
| `ActionDescribeStackResourcesRequestDict` | `amazon_cloudformation/models/action_describe_stack_resources_request.py` |

### client.resources.list_stack_resources

- **Route**: `POST /?Action=ListStackResources`
- **Auth**: `sigv4`
- **Signature**: `def list_stack_resources(body: ActionListStackResourcesRequest | ActionListStackResourcesRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionListStackResourcesRequest` | `amazon_cloudformation/models/action_list_stack_resources_request.py` |
| `ActionListStackResourcesRequestDict` | `amazon_cloudformation/models/action_list_stack_resources_request.py` |

