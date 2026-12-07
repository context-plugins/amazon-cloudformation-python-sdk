<!-- Generated file — do not edit; regenerated with the SDK. -->

# GeneratedTemplate — operations

Accessor: `client.generated_template` · Source: `amazon_cloudformation/apis/generated_template.py` · 6 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.generated_template.create_generated_template

- **Route**: `POST /?Action=CreateGeneratedTemplate`
- **Auth**: `sigv4`
- **Signature**: `def create_generated_template(body: ActionCreateGeneratedTemplateRequest | ActionCreateGeneratedTemplateRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateGeneratedTemplateErrorBody]`
- **Error**: `CreateGeneratedTemplateErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 429, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionCreateGeneratedTemplateRequest` | `amazon_cloudformation/models/action_create_generated_template_request.py` |
| `ActionCreateGeneratedTemplateRequestDict` | `amazon_cloudformation/models/action_create_generated_template_request.py` |
| `CreateGeneratedTemplateErrorBody` | `amazon_cloudformation/errors/create_generated_template_error.py` |

### client.generated_template.delete_generated_template

- **Route**: `POST /?Action=DeleteGeneratedTemplate`
- **Auth**: `sigv4`
- **Signature**: `def delete_generated_template(body: ActionDeleteGeneratedTemplateRequest | ActionDeleteGeneratedTemplateRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteGeneratedTemplateErrorBody]`
- **Error**: `DeleteGeneratedTemplateErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [404, 429, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDeleteGeneratedTemplateRequest` | `amazon_cloudformation/models/action_delete_generated_template_request.py` |
| `ActionDeleteGeneratedTemplateRequestDict` | `amazon_cloudformation/models/action_delete_generated_template_request.py` |
| `DeleteGeneratedTemplateErrorBody` | `amazon_cloudformation/errors/delete_generated_template_error.py` |

### client.generated_template.describe_generated_template

- **Route**: `POST /?Action=DescribeGeneratedTemplate`
- **Auth**: `sigv4`
- **Signature**: `def describe_generated_template(body: ActionDescribeGeneratedTemplateRequest | ActionDescribeGeneratedTemplateRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeGeneratedTemplateErrorBody]`
- **Error**: `DescribeGeneratedTemplateErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [404, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDescribeGeneratedTemplateRequest` | `amazon_cloudformation/models/action_describe_generated_template_request.py` |
| `ActionDescribeGeneratedTemplateRequestDict` | `amazon_cloudformation/models/action_describe_generated_template_request.py` |
| `DescribeGeneratedTemplateErrorBody` | `amazon_cloudformation/errors/describe_generated_template_error.py` |

### client.generated_template.get_generated_template

- **Route**: `POST /?Action=GetGeneratedTemplate`
- **Auth**: `sigv4`
- **Signature**: `def get_generated_template(body: ActionGetGeneratedTemplateRequest | ActionGetGeneratedTemplateRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetGeneratedTemplateErrorBody]`
- **Error**: `GetGeneratedTemplateErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [404, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionGetGeneratedTemplateRequest` | `amazon_cloudformation/models/action_get_generated_template_request.py` |
| `ActionGetGeneratedTemplateRequestDict` | `amazon_cloudformation/models/action_get_generated_template_request.py` |
| `GetGeneratedTemplateErrorBody` | `amazon_cloudformation/errors/get_generated_template_error.py` |

### client.generated_template.list_generated_templates

- **Route**: `POST /?Action=ListGeneratedTemplates`
- **Auth**: `sigv4`
- **Signature**: `def list_generated_templates(body: ActionListGeneratedTemplatesRequest | ActionListGeneratedTemplatesRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionListGeneratedTemplatesRequest` | `amazon_cloudformation/models/action_list_generated_templates_request.py` |
| `ActionListGeneratedTemplatesRequestDict` | `amazon_cloudformation/models/action_list_generated_templates_request.py` |

### client.generated_template.update_generated_template

- **Route**: `POST /?Action=UpdateGeneratedTemplate`
- **Auth**: `sigv4`
- **Signature**: `def update_generated_template(body: ActionUpdateGeneratedTemplateRequest | ActionUpdateGeneratedTemplateRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateGeneratedTemplateErrorBody]`
- **Error**: `UpdateGeneratedTemplateErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionUpdateGeneratedTemplateRequest` | `amazon_cloudformation/models/action_update_generated_template_request.py` |
| `ActionUpdateGeneratedTemplateRequestDict` | `amazon_cloudformation/models/action_update_generated_template_request.py` |
| `UpdateGeneratedTemplateErrorBody` | `amazon_cloudformation/errors/update_generated_template_error.py` |

