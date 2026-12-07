<!-- Generated file — do not edit; regenerated with the SDK. -->

# TypeApi — operations

Accessor: `client.type_api` · Source: `amazon_cloudformation/apis/type_api.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.type_api.deregister_type

- **Route**: `POST /?Action=DeregisterType`
- **Auth**: `sigv4`
- **Signature**: `def deregister_type(body: ActionDeregisterTypeRequest | ActionDeregisterTypeRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeregisterTypeErrorBody]`
- **Error**: `DeregisterTypeErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDeregisterTypeRequest` | `amazon_cloudformation/models/action_deregister_type_request.py` |
| `ActionDeregisterTypeRequestDict` | `amazon_cloudformation/models/action_deregister_type_request.py` |
| `DeregisterTypeErrorBody` | `amazon_cloudformation/errors/deregister_type_error.py` |

### client.type_api.describe_type

- **Route**: `POST /?Action=DescribeType`
- **Auth**: `sigv4`
- **Signature**: `def describe_type(body: ActionDescribeTypeRequest | ActionDescribeTypeRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeTypeErrorBody]`
- **Error**: `DescribeTypeErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDescribeTypeRequest` | `amazon_cloudformation/models/action_describe_type_request.py` |
| `ActionDescribeTypeRequestDict` | `amazon_cloudformation/models/action_describe_type_request.py` |
| `DescribeTypeErrorBody` | `amazon_cloudformation/errors/describe_type_error.py` |

### client.type_api.list_types

- **Route**: `POST /?Action=ListTypes`
- **Auth**: `sigv4`
- **Signature**: `def list_types(body: ActionListTypesRequest | ActionListTypesRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListTypesErrorBody]`
- **Error**: `ListTypesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionListTypesRequest` | `amazon_cloudformation/models/action_list_types_request.py` |
| `ActionListTypesRequestDict` | `amazon_cloudformation/models/action_list_types_request.py` |
| `ListTypesErrorBody` | `amazon_cloudformation/errors/list_types_error.py` |

### client.type_api.register_type

- **Route**: `POST /?Action=RegisterType`
- **Auth**: `sigv4`
- **Signature**: `def register_type(body: ActionRegisterTypeRequest | ActionRegisterTypeRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RegisterTypeErrorBody]`
- **Error**: `RegisterTypeErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionRegisterTypeRequest` | `amazon_cloudformation/models/action_register_type_request.py` |
| `ActionRegisterTypeRequestDict` | `amazon_cloudformation/models/action_register_type_request.py` |
| `RegisterTypeErrorBody` | `amazon_cloudformation/errors/register_type_error.py` |

### client.type_api.test_type

- **Route**: `POST /?Action=TestType`
- **Auth**: `sigv4`
- **Signature**: `def test_type(body: ActionTestTypeRequest | ActionTestTypeRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, TestTypeErrorBody]`
- **Error**: `TestTypeErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionTestTypeRequest` | `amazon_cloudformation/models/action_test_type_request.py` |
| `ActionTestTypeRequestDict` | `amazon_cloudformation/models/action_test_type_request.py` |
| `TestTypeErrorBody` | `amazon_cloudformation/errors/test_type_error.py` |

