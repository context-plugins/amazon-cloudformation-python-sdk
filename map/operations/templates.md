<!-- Generated file — do not edit; regenerated with the SDK. -->

# Templates — operations

Accessor: `client.templates` · Source: `amazon_cloudformation/apis/templates.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.templates.get_template

- **Route**: `POST /?Action=GetTemplate`
- **Auth**: `sigv4`
- **Signature**: `def get_template(body: ActionGetTemplateRequest | ActionGetTemplateRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetTemplateErrorBody]`
- **Error**: `GetTemplateErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [404, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionGetTemplateRequest` | `amazon_cloudformation/models/action_get_template_request.py` |
| `ActionGetTemplateRequestDict` | `amazon_cloudformation/models/action_get_template_request.py` |
| `GetTemplateErrorBody` | `amazon_cloudformation/errors/get_template_error.py` |

### client.templates.get_template_summary2

- **Route**: `POST /?Action=GetTemplateSummary`
- **Auth**: `sigv4`
- **Signature**: `def get_template_summary2(body: ActionGetTemplateSummaryRequest | ActionGetTemplateSummaryRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetTemplateSummary2ErrorBody]`
- **Error**: `GetTemplateSummary2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [404, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionGetTemplateSummaryRequest` | `amazon_cloudformation/models/action_get_template_summary_request.py` |
| `ActionGetTemplateSummaryRequestDict` | `amazon_cloudformation/models/action_get_template_summary_request.py` |
| `GetTemplateSummary2ErrorBody` | `amazon_cloudformation/errors/get_template_summary2_error.py` |

### client.templates.validate_template

- **Route**: `POST /?Action=ValidateTemplate`
- **Auth**: `sigv4`
- **Signature**: `def validate_template(body: ActionValidateTemplateRequest | ActionValidateTemplateRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionValidateTemplateRequest` | `amazon_cloudformation/models/action_validate_template_request.py` |
| `ActionValidateTemplateRequestDict` | `amazon_cloudformation/models/action_validate_template_request.py` |

