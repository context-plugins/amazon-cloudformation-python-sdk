<!-- Generated file — do not edit; regenerated with the SDK. -->

# ResourceScan — operations

Accessor: `client.resource_scan` · Source: `amazon_cloudformation/apis/resource_scan.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.resource_scan.describe_resource_scan

- **Route**: `POST /?Action=DescribeResourceScan`
- **Auth**: `sigv4`
- **Signature**: `def describe_resource_scan(body: ActionDescribeResourceScanRequest | ActionDescribeResourceScanRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeResourceScanErrorBody]`
- **Error**: `DescribeResourceScanErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDescribeResourceScanRequest` | `amazon_cloudformation/models/action_describe_resource_scan_request.py` |
| `ActionDescribeResourceScanRequestDict` | `amazon_cloudformation/models/action_describe_resource_scan_request.py` |
| `DescribeResourceScanErrorBody` | `amazon_cloudformation/errors/describe_resource_scan_error.py` |

### client.resource_scan.list_resource_scans

- **Route**: `POST /?Action=ListResourceScans`
- **Auth**: `sigv4`
- **Signature**: `def list_resource_scans(body: ActionListResourceScansRequest | ActionListResourceScansRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionListResourceScansRequest` | `amazon_cloudformation/models/action_list_resource_scans_request.py` |
| `ActionListResourceScansRequestDict` | `amazon_cloudformation/models/action_list_resource_scans_request.py` |

### client.resource_scan.start_resource_scan

- **Route**: `POST /?Action=StartResourceScan`
- **Auth**: `sigv4`
- **Signature**: `def start_resource_scan(body: ActionStartResourceScanRequest | ActionStartResourceScanRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, StartResourceScanErrorBody]`
- **Error**: `StartResourceScanErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionStartResourceScanRequest` | `amazon_cloudformation/models/action_start_resource_scan_request.py` |
| `ActionStartResourceScanRequestDict` | `amazon_cloudformation/models/action_start_resource_scan_request.py` |
| `StartResourceScanErrorBody` | `amazon_cloudformation/errors/start_resource_scan_error.py` |

