# Raw Reference

**Raw** endpoints, reached through `with_raw_response`, return `ApiResult[T, E]` and never raise for an API error. For the parsed endpoints, see [API Reference](api-reference.md).

> Source: [AmazonCloudformationClient](amazon_cloudformation/client.py)

## Changesets

> Source: [Changesets](amazon_cloudformation/apis/changesets.py)

<details>
<summary><code>def create_change_set(body: ActionCreateChangeSetRequest | ActionCreateChangeSetRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateChangeSetErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a list of changes that will be applied to a stack so that you can review the changes before executing them. You can create a change set for a stack that doesn't exist or an existing stack. If you create a change set for a stack that doesn't exist, the change set shows all of the resources that CloudFormation will create. If you create a change set for an existing stack, CloudFormation compares the stack's information with the information that you submit in the change set and lists the differences. Use change sets to understand which resources CloudFormation will create or change, and how it will change resources in an existing stack, before you create or update a stack. To create a change set for a stack that doesn't exist, for the ChangeSetType parameter, specify CREATE. To create a change set for an existing stack, specify UPDATE for the ChangeSetType parameter. To create a change set for an import operation, specify IMPORT for the ChangeSetType parameter. After the CreateChangeSet call successfully completes, CloudFormation starts creating the change set. To check the status of the change set or to review it, use the DescribeChangeSet action. When you are satisfied with

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.changesets.with_raw_response.create_change_set(
    ActionCreateChangeSetRequest(stack_name="some example string", change_set_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateChangeSetErrorBody
```

**Async**

```python
result = await async_client.changesets.with_raw_response.create_change_set(
    ActionCreateChangeSetRequest(stack_name="some example string", change_set_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateChangeSetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionCreateChangeSetRequest](amazon_cloudformation/models/action_create_change_set_request.py) \| [ActionCreateChangeSetRequestDict](amazon_cloudformation/models/action_create_change_set_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudformation/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudformation/core/results.py)&#91;None, [CreateChangeSetErrorBody](amazon_cloudformation/errors/create_change_set_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateChangeSetErrorBody](amazon_cloudformation/errors/create_change_set_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_cloudformation/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudformation/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_change_set(body: ActionDeleteChangeSetRequest | ActionDeleteChangeSetRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteChangeSetErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the specified change set. Deleting change sets ensures that no one executes the wrong change set. If the call successfully completes, CloudFormation successfully deleted the change set. If IncludeNestedStacks specifies True during the creation of the nested change set, then DeleteChangeSet will delete all change sets that belong to the stacks hierarchy and will also delete all change sets for nested stacks with the status of REVIEW_IN_PROGRESS.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.changesets.with_raw_response.delete_change_set(
    ActionDeleteChangeSetRequest(change_set_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteChangeSetErrorBody
```

**Async**

```python
result = await async_client.changesets.with_raw_response.delete_change_set(
    ActionDeleteChangeSetRequest(change_set_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteChangeSetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDeleteChangeSetRequest](amazon_cloudformation/models/action_delete_change_set_request.py) \| [ActionDeleteChangeSetRequestDict](amazon_cloudformation/models/action_delete_change_set_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudformation/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudformation/core/results.py)&#91;None, [DeleteChangeSetErrorBody](amazon_cloudformation/errors/delete_change_set_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteChangeSetErrorBody](amazon_cloudformation/errors/delete_change_set_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_cloudformation/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudformation/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_change_set(body: ActionDescribeChangeSetRequest | ActionDescribeChangeSetRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeChangeSetErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the inputs for the change set and a list of changes that CloudFormation will make if you execute the change set. For more information, see Update CloudFormation stacks using change sets in the CloudFormation User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.changesets.with_raw_response.describe_change_set(
    ActionDescribeChangeSetRequest(change_set_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeChangeSetErrorBody
```

**Async**

```python
result = await async_client.changesets.with_raw_response.describe_change_set(
    ActionDescribeChangeSetRequest(change_set_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeChangeSetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDescribeChangeSetRequest](amazon_cloudformation/models/action_describe_change_set_request.py) \| [ActionDescribeChangeSetRequestDict](amazon_cloudformation/models/action_describe_change_set_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudformation/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudformation/core/results.py)&#91;None, [DescribeChangeSetErrorBody](amazon_cloudformation/errors/describe_change_set_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeChangeSetErrorBody](amazon_cloudformation/errors/describe_change_set_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[RawError](amazon_cloudformation/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudformation/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def execute_change_set(body: ActionExecuteChangeSetRequest | ActionExecuteChangeSetRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ExecuteChangeSetErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates a stack using the input information that was provided when the specified change set was created. After the call successfully completes, CloudFormation starts updating the stack. Use the DescribeStacks action to view the status of the update. When you execute a change set, CloudFormation deletes all other change sets associated with the stack because they aren't valid for the updated stack. If a stack policy is associated with the stack, CloudFormation enforces the policy during the update. You can't specify a temporary stack policy that overrides the current policy. To create a change set for the entire stack hierarchy, IncludeNestedStacks must have been set to True.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.changesets.with_raw_response.execute_change_set(
    ActionExecuteChangeSetRequest(change_set_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ExecuteChangeSetErrorBody
```

**Async**

```python
result = await async_client.changesets.with_raw_response.execute_change_set(
    ActionExecuteChangeSetRequest(change_set_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ExecuteChangeSetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionExecuteChangeSetRequest](amazon_cloudformation/models/action_execute_change_set_request.py) \| [ActionExecuteChangeSetRequestDict](amazon_cloudformation/models/action_execute_change_set_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudformation/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudformation/core/results.py)&#91;None, [ExecuteChangeSetErrorBody](amazon_cloudformation/errors/execute_change_set_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ExecuteChangeSetErrorBody](amazon_cloudformation/errors/execute_change_set_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_cloudformation/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudformation/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_change_sets(body: ActionListChangeSetsRequest | ActionListChangeSetsRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the ID and status of each active change set for a stack. For example, CloudFormation lists change sets that are in the CREATE_IN_PROGRESS or CREATE_PENDING state.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.changesets.with_raw_response.list_change_sets(
    ActionListChangeSetsRequest(stack_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.changesets.with_raw_response.list_change_sets(
    ActionListChangeSetsRequest(stack_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionListChangeSetsRequest](amazon_cloudformation/models/action_list_change_sets_request.py) \| [ActionListChangeSetsRequestDict](amazon_cloudformation/models/action_list_change_sets_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudformation/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudformation/core/results.py)&#91;None, [RawError](amazon_cloudformation/core/results.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[RawError](amazon_cloudformation/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

## GeneratedTemplate

> Source: [GeneratedTemplate](amazon_cloudformation/apis/generated_template.py)

<details>
<summary><code>def create_generated_template(body: ActionCreateGeneratedTemplateRequest | ActionCreateGeneratedTemplateRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateGeneratedTemplateErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a template from existing resources that are not already managed with CloudFormation. You can check the status of the template generation using the DescribeGeneratedTemplate API action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.generated_template.with_raw_response.create_generated_template(
    ActionCreateGeneratedTemplateRequest(generated_template_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateGeneratedTemplateErrorBody
```

**Async**

```python
result = await async_client.generated_template.with_raw_response.create_generated_template(
    ActionCreateGeneratedTemplateRequest(generated_template_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateGeneratedTemplateErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionCreateGeneratedTemplateRequest](amazon_cloudformation/models/action_create_generated_template_request.py) \| [ActionCreateGeneratedTemplateRequestDict](amazon_cloudformation/models/action_create_generated_template_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudformation/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudformation/core/results.py)&#91;None, [CreateGeneratedTemplateErrorBody](amazon_cloudformation/errors/create_generated_template_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateGeneratedTemplateErrorBody](amazon_cloudformation/errors/create_generated_template_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 429 | <code>[RawError](amazon_cloudformation/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudformation/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_generated_template(body: ActionDeleteGeneratedTemplateRequest | ActionDeleteGeneratedTemplateRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteGeneratedTemplateErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deleted a generated template.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.generated_template.with_raw_response.delete_generated_template(
    ActionDeleteGeneratedTemplateRequest(generated_template_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteGeneratedTemplateErrorBody
```

**Async**

```python
result = await async_client.generated_template.with_raw_response.delete_generated_template(
    ActionDeleteGeneratedTemplateRequest(generated_template_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteGeneratedTemplateErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDeleteGeneratedTemplateRequest](amazon_cloudformation/models/action_delete_generated_template_request.py) \| [ActionDeleteGeneratedTemplateRequestDict](amazon_cloudformation/models/action_delete_generated_template_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudformation/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudformation/core/results.py)&#91;None, [DeleteGeneratedTemplateErrorBody](amazon_cloudformation/errors/delete_generated_template_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteGeneratedTemplateErrorBody](amazon_cloudformation/errors/delete_generated_template_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404, 429 | <code>[RawError](amazon_cloudformation/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudformation/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_generated_template(body: ActionDescribeGeneratedTemplateRequest | ActionDescribeGeneratedTemplateRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeGeneratedTemplateErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Describes a generated template. The output includes details about the progress of the creation of a generated template started by a CreateGeneratedTemplate API action or the update of a generated template started with an UpdateGeneratedTemplate API action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.generated_template.with_raw_response.describe_generated_template(
    ActionDescribeGeneratedTemplateRequest(generated_template_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeGeneratedTemplateErrorBody
```

**Async**

```python
result = await async_client.generated_template.with_raw_response.describe_generated_template(
    ActionDescribeGeneratedTemplateRequest(generated_template_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeGeneratedTemplateErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDescribeGeneratedTemplateRequest](amazon_cloudformation/models/action_describe_generated_template_request.py) \| [ActionDescribeGeneratedTemplateRequestDict](amazon_cloudformation/models/action_describe_generated_template_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudformation/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudformation/core/results.py)&#91;None, [DescribeGeneratedTemplateErrorBody](amazon_cloudformation/errors/describe_generated_template_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeGeneratedTemplateErrorBody](amazon_cloudformation/errors/describe_generated_template_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[RawError](amazon_cloudformation/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudformation/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_generated_template(body: ActionGetGeneratedTemplateRequest | ActionGetGeneratedTemplateRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetGeneratedTemplateErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves a generated template. If the template is in an InProgress or Pending status then the template returned will be the template when the template was last in a Complete status. If the template has not yet been in a Complete status then an empty template will be returned.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.generated_template.with_raw_response.get_generated_template(
    ActionGetGeneratedTemplateRequest(generated_template_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetGeneratedTemplateErrorBody
```

**Async**

```python
result = await async_client.generated_template.with_raw_response.get_generated_template(
    ActionGetGeneratedTemplateRequest(generated_template_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetGeneratedTemplateErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionGetGeneratedTemplateRequest](amazon_cloudformation/models/action_get_generated_template_request.py) \| [ActionGetGeneratedTemplateRequestDict](amazon_cloudformation/models/action_get_generated_template_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudformation/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudformation/core/results.py)&#91;None, [GetGeneratedTemplateErrorBody](amazon_cloudformation/errors/get_generated_template_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetGeneratedTemplateErrorBody](amazon_cloudformation/errors/get_generated_template_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[RawError](amazon_cloudformation/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudformation/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_generated_templates(body: ActionListGeneratedTemplatesRequest | ActionListGeneratedTemplatesRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists your generated templates in this Region.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.generated_template.with_raw_response.list_generated_templates(ActionListGeneratedTemplatesRequest())
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.generated_template.with_raw_response.list_generated_templates(
    ActionListGeneratedTemplatesRequest()
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionListGeneratedTemplatesRequest](amazon_cloudformation/models/action_list_generated_templates_request.py) \| [ActionListGeneratedTemplatesRequestDict](amazon_cloudformation/models/action_list_generated_templates_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudformation/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudformation/core/results.py)&#91;None, [RawError](amazon_cloudformation/core/results.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[RawError](amazon_cloudformation/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_generated_template(body: ActionUpdateGeneratedTemplateRequest | ActionUpdateGeneratedTemplateRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateGeneratedTemplateErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates a generated template. This can be used to change the name, add and remove resources, refresh resources, and change the DeletionPolicy and UpdateReplacePolicy settings. You can check the status of the update to the generated template using the DescribeGeneratedTemplate API action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.generated_template.with_raw_response.update_generated_template(
    ActionUpdateGeneratedTemplateRequest(generated_template_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateGeneratedTemplateErrorBody
```

**Async**

```python
result = await async_client.generated_template.with_raw_response.update_generated_template(
    ActionUpdateGeneratedTemplateRequest(generated_template_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateGeneratedTemplateErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionUpdateGeneratedTemplateRequest](amazon_cloudformation/models/action_update_generated_template_request.py) \| [ActionUpdateGeneratedTemplateRequestDict](amazon_cloudformation/models/action_update_generated_template_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudformation/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudformation/core/results.py)&#91;None, [UpdateGeneratedTemplateErrorBody](amazon_cloudformation/errors/update_generated_template_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateGeneratedTemplateErrorBody](amazon_cloudformation/errors/update_generated_template_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_cloudformation/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudformation/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Operations

> Source: [Operations](amazon_cloudformation/apis/operations.py)

<details>
<summary><code>def activate_organizations_access(body: ActionActivateOrganizationsAccessRequest | ActionActivateOrganizationsAccessRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ActivateOrganizationsAccessErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Activate trusted access with Organizations. With trusted access between StackSets and Organizations activated, the management account has permissions to create and manage StackSets for your organization.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.activate_organizations_access(ActionActivateOrganizationsAccessRequest())
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ActivateOrganizationsAccessErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.activate_organizations_access(
    ActionActivateOrganizationsAccessRequest()
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ActivateOrganizationsAccessErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionActivateOrganizationsAccessRequest](amazon_cloudformation/models/action_activate_organizations_access_request.py) \| [ActionActivateOrganizationsAccessRequestDict](amazon_cloudformation/models/action_activate_organizations_access_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudformation/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudformation/core/results.py)&#91;None, [ActivateOrganizationsAccessErrorBody](amazon_cloudformation/errors/activate_organizations_access_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ActivateOrganizationsAccessErrorBody](amazon_cloudformation/errors/activate_organizations_access_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_cloudformation/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudformation/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def activate_type(body: ActionActivateTypeRequest | ActionActivateTypeRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ActivateTypeErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Activates a public third-party extension, such as a resource or module, to make it available for use in stack templates in your current account and Region. It can also create CloudFormation Hooks, which allow you to evaluate resource configurations before CloudFormation provisions them. Hooks integrate with both CloudFormation and Cloud Control API operations. After you activate an extension, you can use SetTypeConfiguration to set specific properties for the extension. To see which extensions have been activated, use ListTypes. To see configuration details for an extension, use DescribeType. For more information, see Activate a third-party public extension in your account in the CloudFormation User Guide. For information about creating Hooks, see the CloudFormation Hooks User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.activate_type(ActionActivateTypeRequest())
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ActivateTypeErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.activate_type(ActionActivateTypeRequest())
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ActivateTypeErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionActivateTypeRequest](amazon_cloudformation/models/action_activate_type_request.py) \| [ActionActivateTypeRequestDict](amazon_cloudformation/models/action_activate_type_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudformation/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudformation/core/results.py)&#91;None, [ActivateTypeErrorBody](amazon_cloudformation/errors/activate_type_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ActivateTypeErrorBody](amazon_cloudformation/errors/activate_type_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_cloudformation/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudformation/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def batch_describe_type_configurations(body: ActionBatchDescribeTypeConfigurationsRequest | ActionBatchDescribeTypeConfigurationsRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, BatchDescribeTypeConfigurationsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns configuration data for the specified CloudFormation extensions, from the CloudFormation registry in your current account and Region. For more information, see Edit configuration data for extensions in your account in the CloudFormation User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.batch_describe_type_configurations(
    ActionBatchDescribeTypeConfigurationsRequest(type_configuration_identifiers=[TypeConfigurationIdentifier()])
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchDescribeTypeConfigurationsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.batch_describe_type_configurations(
    ActionBatchDescribeTypeConfigurationsRequest(type_configuration_identifiers=[TypeConfigurationIdentifier()])
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchDescribeTypeConfigurationsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionBatchDescribeTypeConfigurationsRequest](amazon_cloudformation/models/action_batch_describe_type_configurations_request.py) \| [ActionBatchDescribeTypeConfigurationsRequestDict](amazon_cloudformation/models/action_batch_describe_type_configurations_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudformation/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudformation/core/results.py)&#91;None, [BatchDescribeTypeConfigurationsErrorBody](amazon_cloudformation/errors/batch_describe_type_configurations_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[BatchDescribeTypeConfigurationsErrorBody](amazon_cloudformation/errors/batch_describe_type_configurations_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_cloudformation/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudformation/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def cancel_update_stack(body: ActionCancelUpdateStackRequest | ActionCancelUpdateStackRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CancelUpdateStackErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Cancels an update on the specified stack. If the call completes successfully, the stack rolls back the update and reverts to the previous stack configuration. You can cancel only stacks that are in the UPDATE_IN_PROGRESS state.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.cancel_update_stack(
    ActionCancelUpdateStackRequest(stack_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CancelUpdateStackErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.cancel_update_stack(
    ActionCancelUpdateStackRequest(stack_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CancelUpdateStackErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionCancelUpdateStackRequest](amazon_cloudformation/models/action_cancel_update_stack_request.py) \| [ActionCancelUpdateStackRequestDict](amazon_cloudformation/models/action_cancel_update_stack_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudformation/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudformation/core/results.py)&#91;None, [CancelUpdateStackErrorBody](amazon_cloudformation/errors/cancel_update_stack_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CancelUpdateStackErrorBody](amazon_cloudformation/errors/cancel_update_stack_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_cloudformation/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudformation/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def continue_update_rollback(body: ActionContinueUpdateRollbackRequest | ActionContinueUpdateRollbackRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ContinueUpdateRollbackErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Continues rolling back a stack from UPDATE_ROLLBACK_FAILED to UPDATE_ROLLBACK_COMPLETE state. Depending on the cause of the failure, you can manually fix the error and continue the rollback. By continuing the rollback, you can return your stack to a working state (the UPDATE_ROLLBACK_COMPLETE state) and then try to update the stack again. A stack enters the UPDATE_ROLLBACK_FAILED state when CloudFormation can't roll back all changes after a failed stack update. For example, this might occur when a stack attempts to roll back to an old database that was deleted outside of CloudFormation. Because CloudFormation doesn't know the instance was deleted, it assumes the instance still exists and attempts to roll back to it, causing the update rollback to fail. For more information, see Continue rolling back an update in the CloudFormation User Guide. For information for troubleshooting a failed update rollback, see Update rollback failed. ForceRollback and ResourcesToSkip are mutually exclusive. For details, see ContinueUpdateRollbackInput$ForceRollback.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.continue_update_rollback(
    ActionContinueUpdateRollbackRequest(stack_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ContinueUpdateRollbackErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.continue_update_rollback(
    ActionContinueUpdateRollbackRequest(stack_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ContinueUpdateRollbackErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionContinueUpdateRollbackRequest](amazon_cloudformation/models/action_continue_update_rollback_request.py) \| [ActionContinueUpdateRollbackRequestDict](amazon_cloudformation/models/action_continue_update_rollback_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudformation/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudformation/core/results.py)&#91;None, [ContinueUpdateRollbackErrorBody](amazon_cloudformation/errors/continue_update_rollback_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ContinueUpdateRollbackErrorBody](amazon_cloudformation/errors/continue_update_rollback_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_cloudformation/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudformation/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def deactivate_organizations_access(body: ActionDeactivateOrganizationsAccessRequest | ActionDeactivateOrganizationsAccessRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeactivateOrganizationsAccessErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deactivates trusted access with Organizations. If trusted access is deactivated, the management account does not have permissions to create and manage service-managed StackSets for your organization.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.deactivate_organizations_access(
    ActionDeactivateOrganizationsAccessRequest()
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeactivateOrganizationsAccessErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.deactivate_organizations_access(
    ActionDeactivateOrganizationsAccessRequest()
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeactivateOrganizationsAccessErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDeactivateOrganizationsAccessRequest](amazon_cloudformation/models/action_deactivate_organizations_access_request.py) \| [ActionDeactivateOrganizationsAccessRequestDict](amazon_cloudformation/models/action_deactivate_organizations_access_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudformation/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudformation/core/results.py)&#91;None, [DeactivateOrganizationsAccessErrorBody](amazon_cloudformation/errors/deactivate_organizations_access_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeactivateOrganizationsAccessErrorBody](amazon_cloudformation/errors/deactivate_organizations_access_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_cloudformation/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudformation/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def deactivate_type(body: ActionDeactivateTypeRequest | ActionDeactivateTypeRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeactivateTypeErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deactivates a public third-party extension, such as a resource or module, or a CloudFormation Hook when you no longer use it. Deactivating an extension deletes the configuration details that are associated with it. To temporarily disable a CloudFormation Hook instead, you can use SetTypeConfiguration. Once deactivated, an extension can't be used in any CloudFormation operation. This includes stack update operations where the stack template includes the extension, even if no updates are being made to the extension. In addition, deactivated extensions aren't automatically updated if a new version of the extension is released. To see which extensions are currently activated, use ListTypes.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.deactivate_type(ActionDeactivateTypeRequest())
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeactivateTypeErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.deactivate_type(ActionDeactivateTypeRequest())
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeactivateTypeErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDeactivateTypeRequest](amazon_cloudformation/models/action_deactivate_type_request.py) \| [ActionDeactivateTypeRequestDict](amazon_cloudformation/models/action_deactivate_type_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudformation/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudformation/core/results.py)&#91;None, [DeactivateTypeErrorBody](amazon_cloudformation/errors/deactivate_type_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeactivateTypeErrorBody](amazon_cloudformation/errors/deactivate_type_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_cloudformation/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudformation/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_account_limits(body: ActionDescribeAccountLimitsRequest | ActionDescribeAccountLimitsRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves your account's CloudFormation limits, such as the maximum number of stacks that you can create in your account. For more information about account limits, see Understand CloudFormation quotas in the CloudFormation User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.describe_account_limits(ActionDescribeAccountLimitsRequest())
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.operations.with_raw_response.describe_account_limits(ActionDescribeAccountLimitsRequest())
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDescribeAccountLimitsRequest](amazon_cloudformation/models/action_describe_account_limits_request.py) \| [ActionDescribeAccountLimitsRequestDict](amazon_cloudformation/models/action_describe_account_limits_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudformation/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudformation/core/results.py)&#91;None, [RawError](amazon_cloudformation/core/results.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[RawError](amazon_cloudformation/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_change_set_hooks(body: ActionDescribeChangeSetHooksRequest | ActionDescribeChangeSetHooksRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeChangeSetHooksErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns Hook-related information for the change set and a list of changes that CloudFormation makes when you run the change set.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.describe_change_set_hooks(
    ActionDescribeChangeSetHooksRequest(change_set_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeChangeSetHooksErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.describe_change_set_hooks(
    ActionDescribeChangeSetHooksRequest(change_set_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeChangeSetHooksErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDescribeChangeSetHooksRequest](amazon_cloudformation/models/action_describe_change_set_hooks_request.py) \| [ActionDescribeChangeSetHooksRequestDict](amazon_cloudformation/models/action_describe_change_set_hooks_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudformation/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudformation/core/results.py)&#91;None, [DescribeChangeSetHooksErrorBody](amazon_cloudformation/errors/describe_change_set_hooks_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeChangeSetHooksErrorBody](amazon_cloudformation/errors/describe_change_set_hooks_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[RawError](amazon_cloudformation/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudformation/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_events(body: ActionDescribeEventsRequest | ActionDescribeEventsRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns CloudFormation events based on flexible query criteria. Groups events by operation ID, enabling you to focus on individual stack operations during deployment. An operation is any action performed on a stack, including stack lifecycle actions (Create, Update, Delete, Rollback), change set creation, nested stack creation, and automatic rollbacks triggered by failures. Each operation has a unique identifier (Operation ID) and represents a discrete change attempt on the stack. Returns different types of events including: Progress events - Status updates during stack operation execution. Validation errors - Failures from CloudFormation Early Validations. Provisioning errors - Resource creation and update failures. Hook invocation errors - Failures from CloudFormation Hook during stack operations. One of ChangeSetName, OperationId or StackName must be specified as input.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.describe_events(ActionDescribeEventsRequest())
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.operations.with_raw_response.describe_events(ActionDescribeEventsRequest())
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDescribeEventsRequest](amazon_cloudformation/models/action_describe_events_request.py) \| [ActionDescribeEventsRequestDict](amazon_cloudformation/models/action_describe_events_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudformation/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudformation/core/results.py)&#91;None, [RawError](amazon_cloudformation/core/results.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[RawError](amazon_cloudformation/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_organizations_access(body: ActionDescribeOrganizationsAccessRequest | ActionDescribeOrganizationsAccessRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeOrganizationsAccessErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves information about the account's OrganizationAccess status. This API can be called either by the management account or the delegated administrator by using the CallAs parameter. This API can also be called without the CallAs parameter by the management account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.describe_organizations_access(ActionDescribeOrganizationsAccessRequest())
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeOrganizationsAccessErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.describe_organizations_access(
    ActionDescribeOrganizationsAccessRequest()
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeOrganizationsAccessErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDescribeOrganizationsAccessRequest](amazon_cloudformation/models/action_describe_organizations_access_request.py) \| [ActionDescribeOrganizationsAccessRequestDict](amazon_cloudformation/models/action_describe_organizations_access_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudformation/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudformation/core/results.py)&#91;None, [DescribeOrganizationsAccessErrorBody](amazon_cloudformation/errors/describe_organizations_access_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeOrganizationsAccessErrorBody](amazon_cloudformation/errors/describe_organizations_access_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_cloudformation/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudformation/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_publisher(body: ActionDescribePublisherRequest | ActionDescribePublisherRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribePublisherErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about a CloudFormation extension publisher. If you don't supply a PublisherId, and you have registered as an extension publisher, DescribePublisher returns information about your own publisher account. For more information about registering as a publisher, see: RegisterPublisher Publishing extensions to make them available for public use in the CloudFormation Command Line Interface (CLI) User Guide

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.describe_publisher(ActionDescribePublisherRequest())
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribePublisherErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.describe_publisher(ActionDescribePublisherRequest())
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribePublisherErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDescribePublisherRequest](amazon_cloudformation/models/action_describe_publisher_request.py) \| [ActionDescribePublisherRequestDict](amazon_cloudformation/models/action_describe_publisher_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudformation/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudformation/core/results.py)&#91;None, [DescribePublisherErrorBody](amazon_cloudformation/errors/describe_publisher_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribePublisherErrorBody](amazon_cloudformation/errors/describe_publisher_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_cloudformation/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudformation/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_stack_drift_detection_status(body: ActionDescribeStackDriftDetectionStatusRequest | ActionDescribeStackDriftDetectionStatusRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about a stack drift detection operation. A stack drift detection operation detects whether a stack's actual configuration differs, or has drifted, from its expected configuration, as defined in the stack template and any values specified as template parameters. A stack is considered to have drifted if one or more of its resources have drifted. For more information about stack and resource drift, see Detect unmanaged configuration changes to stacks and resources with drift detection. Use DetectStackDrift to initiate a stack drift detection operation. DetectStackDrift returns a StackDriftDetectionId you can use to monitor the progress of the operation using DescribeStackDriftDetectionStatus. Once the drift detection operation has completed, use DescribeStackResourceDrifts to return drift information about the stack and its resources.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.describe_stack_drift_detection_status(
    ActionDescribeStackDriftDetectionStatusRequest(stack_drift_detection_id="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.operations.with_raw_response.describe_stack_drift_detection_status(
    ActionDescribeStackDriftDetectionStatusRequest(stack_drift_detection_id="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDescribeStackDriftDetectionStatusRequest](amazon_cloudformation/models/action_describe_stack_drift_detection_status_request.py) \| [ActionDescribeStackDriftDetectionStatusRequestDict](amazon_cloudformation/models/action_describe_stack_drift_detection_status_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudformation/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudformation/core/results.py)&#91;None, [RawError](amazon_cloudformation/core/results.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[RawError](amazon_cloudformation/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_stack_events(body: ActionDescribeStackEventsRequest | ActionDescribeStackEventsRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns all stack related events for a specified stack in reverse chronological order. For more information about a stack's event history, see Understand CloudFormation stack creation events in the CloudFormation User Guide. You can list events for stacks that have failed to create or have been deleted by specifying the unique stack identifier (stack ID).

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.describe_stack_events(
    ActionDescribeStackEventsRequest(stack_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.operations.with_raw_response.describe_stack_events(
    ActionDescribeStackEventsRequest(stack_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDescribeStackEventsRequest](amazon_cloudformation/models/action_describe_stack_events_request.py) \| [ActionDescribeStackEventsRequestDict](amazon_cloudformation/models/action_describe_stack_events_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudformation/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudformation/core/results.py)&#91;None, [RawError](amazon_cloudformation/core/results.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[RawError](amazon_cloudformation/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_stack_resource(body: ActionDescribeStackResourceRequest | ActionDescribeStackResourceRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a description of the specified resource in the specified stack. For deleted stacks, DescribeStackResource returns resource information for up to 90 days after the stack has been deleted.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.describe_stack_resource(
    ActionDescribeStackResourceRequest(stack_name="some example string", logical_resource_id="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.operations.with_raw_response.describe_stack_resource(
    ActionDescribeStackResourceRequest(stack_name="some example string", logical_resource_id="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDescribeStackResourceRequest](amazon_cloudformation/models/action_describe_stack_resource_request.py) \| [ActionDescribeStackResourceRequestDict](amazon_cloudformation/models/action_describe_stack_resource_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudformation/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudformation/core/results.py)&#91;None, [RawError](amazon_cloudformation/core/results.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[RawError](amazon_cloudformation/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_stack_resource_drifts(body: ActionDescribeStackResourceDriftsRequest | ActionDescribeStackResourceDriftsRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns drift information for the resources that have been checked for drift in the specified stack. This includes actual and expected configuration values for resources where CloudFormation detects configuration drift. For a given stack, there will be one StackResourceDrift for each stack resource that has been checked for drift. Resources that haven't yet been checked for drift aren't included. Resources that don't currently support drift detection aren't checked, and so not included. For a list of resources that support drift detection, see Resource type support for imports and drift detection. Use DetectStackResourceDrift to detect drift on individual resources, or DetectStackDrift to detect drift on all supported resources for a given stack.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.describe_stack_resource_drifts(
    ActionDescribeStackResourceDriftsRequest(stack_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.operations.with_raw_response.describe_stack_resource_drifts(
    ActionDescribeStackResourceDriftsRequest(stack_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDescribeStackResourceDriftsRequest](amazon_cloudformation/models/action_describe_stack_resource_drifts_request.py) \| [ActionDescribeStackResourceDriftsRequestDict](amazon_cloudformation/models/action_describe_stack_resource_drifts_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudformation/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudformation/core/results.py)&#91;None, [RawError](amazon_cloudformation/core/results.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[RawError](amazon_cloudformation/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_type_registration(body: ActionDescribeTypeRegistrationRequest | ActionDescribeTypeRegistrationRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeTypeRegistrationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about an extension's registration, including its current status and type and version identifiers. When you initiate a registration request using RegisterType, you can then use DescribeTypeRegistration to monitor the progress of that registration request. Once the registration request has completed, use DescribeType to return detailed information about an extension.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.describe_type_registration(
    ActionDescribeTypeRegistrationRequest(registration_token="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeTypeRegistrationErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.describe_type_registration(
    ActionDescribeTypeRegistrationRequest(registration_token="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeTypeRegistrationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDescribeTypeRegistrationRequest](amazon_cloudformation/models/action_describe_type_registration_request.py) \| [ActionDescribeTypeRegistrationRequestDict](amazon_cloudformation/models/action_describe_type_registration_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudformation/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudformation/core/results.py)&#91;None, [DescribeTypeRegistrationErrorBody](amazon_cloudformation/errors/describe_type_registration_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeTypeRegistrationErrorBody](amazon_cloudformation/errors/describe_type_registration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_cloudformation/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudformation/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def detect_stack_drift(body: ActionDetectStackDriftRequest | ActionDetectStackDriftRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Detects whether a stack's actual configuration differs, or has drifted, from its expected configuration, as defined in the stack template and any values specified as template parameters. For each resource in the stack that supports drift detection, CloudFormation compares the actual configuration of the resource with its expected template configuration. Only resource properties explicitly defined in the stack template are checked for drift. A stack is considered to have drifted if one or more of its resources differ from their expected template configurations. For more information, see Detect unmanaged configuration changes to stacks and resources with drift detection. Use DetectStackDrift to detect drift on all supported resources for a given stack, or DetectStackResourceDrift to detect drift on individual resources. For a list of stack resources that currently support drift detection, see Resource type support for imports and drift detection. DetectStackDrift can take up to several minutes, depending on the number of resources contained within the stack. Use DescribeStackDriftDetectionStatus to monitor the progress of a detect stack drift operation. Once the drift detection opera

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.detect_stack_drift(
    ActionDetectStackDriftRequest(stack_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.operations.with_raw_response.detect_stack_drift(
    ActionDetectStackDriftRequest(stack_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDetectStackDriftRequest](amazon_cloudformation/models/action_detect_stack_drift_request.py) \| [ActionDetectStackDriftRequestDict](amazon_cloudformation/models/action_detect_stack_drift_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudformation/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudformation/core/results.py)&#91;None, [RawError](amazon_cloudformation/core/results.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[RawError](amazon_cloudformation/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def detect_stack_resource_drift(body: ActionDetectStackResourceDriftRequest | ActionDetectStackResourceDriftRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about whether a resource's actual configuration differs, or has drifted, from its expected configuration, as defined in the stack template and any values specified as template parameters. This information includes actual and expected property values for resources in which CloudFormation detects drift. Only resource properties explicitly defined in the stack template are checked for drift. For more information about stack and resource drift, see Detect unmanaged configuration changes to stacks and resources with drift detection. Use DetectStackResourceDrift to detect drift on individual resources, or DetectStackDrift to detect drift on all resources in a given stack that support drift detection. Resources that don't currently support drift detection can't be checked. For a list of resources that support drift detection, see Resource type support for imports and drift detection.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.detect_stack_resource_drift(
    ActionDetectStackResourceDriftRequest(stack_name="some example string", logical_resource_id="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.operations.with_raw_response.detect_stack_resource_drift(
    ActionDetectStackResourceDriftRequest(stack_name="some example string", logical_resource_id="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDetectStackResourceDriftRequest](amazon_cloudformation/models/action_detect_stack_resource_drift_request.py) \| [ActionDetectStackResourceDriftRequestDict](amazon_cloudformation/models/action_detect_stack_resource_drift_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudformation/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudformation/core/results.py)&#91;None, [RawError](amazon_cloudformation/core/results.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[RawError](amazon_cloudformation/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def detect_stack_set_drift(body: ActionDetectStackSetDriftRequest | ActionDetectStackSetDriftRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DetectStackSetDriftErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Detect drift on a StackSet. When CloudFormation performs drift detection on a StackSet, it performs drift detection on the stack associated with each stack instance in the StackSet. For more information, see Performing drift detection on CloudFormation StackSets. DetectStackSetDrift returns the OperationId of the StackSet drift detection operation. Use this operation id with DescribeStackSetOperation to monitor the progress of the drift detection operation. The drift detection operation may take some time, depending on the number of stack instances included in the StackSet, in addition to the number of resources included in each stack. Once the operation has completed, use the following actions to return drift information: Use DescribeStackSet to return detailed information about the stack set, including detailed information about the last completed drift operation performed on the StackSet. (Information about drift operations that are in progress isn't included.) Use ListStackInstances to return a list of stack instances belonging to the StackSet, including the drift status and last drift time checked of each instance. Use DescribeStackInstance to return detailed information about

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.detect_stack_set_drift(
    ActionDetectStackSetDriftRequest(stack_set_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DetectStackSetDriftErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.detect_stack_set_drift(
    ActionDetectStackSetDriftRequest(stack_set_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DetectStackSetDriftErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDetectStackSetDriftRequest](amazon_cloudformation/models/action_detect_stack_set_drift_request.py) \| [ActionDetectStackSetDriftRequestDict](amazon_cloudformation/models/action_detect_stack_set_drift_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudformation/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudformation/core/results.py)&#91;None, [DetectStackSetDriftErrorBody](amazon_cloudformation/errors/detect_stack_set_drift_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DetectStackSetDriftErrorBody](amazon_cloudformation/errors/detect_stack_set_drift_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 409 | <code>[RawError](amazon_cloudformation/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudformation/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def estimate_template_cost(body: ActionEstimateTemplateCostRequest | ActionEstimateTemplateCostRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the estimated monthly cost of a template. The return value is an Amazon Web Services Simple Monthly Calculator URL with a query string that describes the resources required to run the template.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.estimate_template_cost(ActionEstimateTemplateCostRequest())
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.operations.with_raw_response.estimate_template_cost(ActionEstimateTemplateCostRequest())
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionEstimateTemplateCostRequest](amazon_cloudformation/models/action_estimate_template_cost_request.py) \| [ActionEstimateTemplateCostRequestDict](amazon_cloudformation/models/action_estimate_template_cost_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudformation/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudformation/core/results.py)&#91;None, [RawError](amazon_cloudformation/core/results.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[RawError](amazon_cloudformation/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_hook_result(body: ActionGetHookResultRequest | ActionGetHookResultRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetHookResultErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves detailed information and remediation guidance for a Hook invocation result. If the Hook uses a KMS key to encrypt annotations, callers of the GetHookResult operation must have kms:Decrypt permissions. For more information, see KMS key policy and permissions for encrypting CloudFormation Hooks results at rest in the CloudFormation Hooks User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_hook_result(ActionGetHookResultRequest())
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetHookResultErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_hook_result(ActionGetHookResultRequest())
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetHookResultErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionGetHookResultRequest](amazon_cloudformation/models/action_get_hook_result_request.py) \| [ActionGetHookResultRequestDict](amazon_cloudformation/models/action_get_hook_result_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudformation/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudformation/core/results.py)&#91;None, [GetHookResultErrorBody](amazon_cloudformation/errors/get_hook_result_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetHookResultErrorBody](amazon_cloudformation/errors/get_hook_result_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[RawError](amazon_cloudformation/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudformation/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_stack_policy(body: ActionGetStackPolicyRequest | ActionGetStackPolicyRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the stack policy for a specified stack. If a stack doesn't have a policy, a null value is returned.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_stack_policy(
    ActionGetStackPolicyRequest(stack_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_stack_policy(
    ActionGetStackPolicyRequest(stack_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionGetStackPolicyRequest](amazon_cloudformation/models/action_get_stack_policy_request.py) \| [ActionGetStackPolicyRequestDict](amazon_cloudformation/models/action_get_stack_policy_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudformation/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudformation/core/results.py)&#91;None, [RawError](amazon_cloudformation/core/results.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[RawError](amazon_cloudformation/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_template_summary(body: ActionGetTemplateSummaryRequest | ActionGetTemplateSummaryRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetTemplateSummaryErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about a new or existing template. The GetTemplateSummary action is useful for viewing parameter information, such as default parameter values and parameter types, before you create or update a stack or StackSet. You can use the GetTemplateSummary action when you submit a template, or you can get template information for a StackSet, or a running or deleted stack. For deleted stacks, GetTemplateSummary returns the template information for up to 90 days after the stack has been deleted. If the template doesn't exist, a ValidationError is returned.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_template_summary(ActionGetTemplateSummaryRequest())
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetTemplateSummaryErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_template_summary(ActionGetTemplateSummaryRequest())
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetTemplateSummaryErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionGetTemplateSummaryRequest](amazon_cloudformation/models/action_get_template_summary_request.py) \| [ActionGetTemplateSummaryRequestDict](amazon_cloudformation/models/action_get_template_summary_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudformation/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudformation/core/results.py)&#91;None, [GetTemplateSummaryErrorBody](amazon_cloudformation/errors/get_template_summary_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetTemplateSummaryErrorBody](amazon_cloudformation/errors/get_template_summary_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[RawError](amazon_cloudformation/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudformation/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_exports(body: ActionListExportsRequest | ActionListExportsRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists all exported output values in the account and Region in which you call this action. Use this action to see the exported output values that you can import into other stacks. To import values, use the Fn::ImportValue function. For more information, see Get exported outputs from a deployed CloudFormation stack.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_exports(ActionListExportsRequest())
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_exports(ActionListExportsRequest())
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionListExportsRequest](amazon_cloudformation/models/action_list_exports_request.py) \| [ActionListExportsRequestDict](amazon_cloudformation/models/action_list_exports_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudformation/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudformation/core/results.py)&#91;None, [RawError](amazon_cloudformation/core/results.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[RawError](amazon_cloudformation/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_hook_results(body: ActionListHookResultsRequest | ActionListHookResultsRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListHookResultsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns summaries of invoked Hooks. For more information, see View invocation summaries for CloudFormation Hooks in the CloudFormation Hooks User Guide. This operation supports the following parameter combinations: No parameters: Returns all Hook invocation summaries. TypeArn only: Returns summaries for a specific Hook. TypeArn and Status: Returns summaries for a specific Hook filtered by status. TargetId and TargetType: Returns summaries for a specific Hook invocation target.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_hook_results(ActionListHookResultsRequest())
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListHookResultsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_hook_results(ActionListHookResultsRequest())
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListHookResultsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionListHookResultsRequest](amazon_cloudformation/models/action_list_hook_results_request.py) \| [ActionListHookResultsRequestDict](amazon_cloudformation/models/action_list_hook_results_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudformation/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudformation/core/results.py)&#91;None, [ListHookResultsErrorBody](amazon_cloudformation/errors/list_hook_results_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListHookResultsErrorBody](amazon_cloudformation/errors/list_hook_results_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[RawError](amazon_cloudformation/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudformation/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_imports(body: ActionListImportsRequest | ActionListImportsRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists all stacks that are importing an exported output value. To modify or remove an exported output value, first use this action to see which stacks are using it. To see the exported output values in your account, see ListExports. For more information about importing an exported output value, see the Fn::ImportValue function.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_imports(ActionListImportsRequest(export_name="some example string"))
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_imports(
    ActionListImportsRequest(export_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionListImportsRequest](amazon_cloudformation/models/action_list_imports_request.py) \| [ActionListImportsRequestDict](amazon_cloudformation/models/action_list_imports_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudformation/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudformation/core/results.py)&#91;None, [RawError](amazon_cloudformation/core/results.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[RawError](amazon_cloudformation/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_resource_scan_related_resources(body: ActionListResourceScanRelatedResourcesRequest | ActionListResourceScanRelatedResourcesRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListResourceScanRelatedResourcesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the related resources for a list of resources from a resource scan. The response indicates whether each returned resource is already managed by CloudFormation.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_resource_scan_related_resources(
    ActionListResourceScanRelatedResourcesRequest(
        resource_scan_id="some example string",
        resources=[
            ScannedResourceIdentifier(
                resource_type="some example string", resource_identifier={"key": "some example string"}
            ),
        ],
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListResourceScanRelatedResourcesErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_resource_scan_related_resources(
    ActionListResourceScanRelatedResourcesRequest(
        resource_scan_id="some example string",
        resources=[
            ScannedResourceIdentifier(
                resource_type="some example string", resource_identifier={"key": "some example string"}
            ),
        ],
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListResourceScanRelatedResourcesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionListResourceScanRelatedResourcesRequest](amazon_cloudformation/models/action_list_resource_scan_related_resources_request.py) \| [ActionListResourceScanRelatedResourcesRequestDict](amazon_cloudformation/models/action_list_resource_scan_related_resources_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudformation/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudformation/core/results.py)&#91;None, [ListResourceScanRelatedResourcesErrorBody](amazon_cloudformation/errors/list_resource_scan_related_resources_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListResourceScanRelatedResourcesErrorBody](amazon_cloudformation/errors/list_resource_scan_related_resources_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_cloudformation/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudformation/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_resource_scan_resources(body: ActionListResourceScanResourcesRequest | ActionListResourceScanResourcesRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListResourceScanResourcesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the resources from a resource scan. The results can be filtered by resource identifier, resource type prefix, tag key, and tag value. Only resources that match all specified filters are returned. The response indicates whether each returned resource is already managed by CloudFormation.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_resource_scan_resources(
    ActionListResourceScanResourcesRequest(resource_scan_id="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListResourceScanResourcesErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_resource_scan_resources(
    ActionListResourceScanResourcesRequest(resource_scan_id="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListResourceScanResourcesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionListResourceScanResourcesRequest](amazon_cloudformation/models/action_list_resource_scan_resources_request.py) \| [ActionListResourceScanResourcesRequestDict](amazon_cloudformation/models/action_list_resource_scan_resources_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudformation/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudformation/core/results.py)&#91;None, [ListResourceScanResourcesErrorBody](amazon_cloudformation/errors/list_resource_scan_resources_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListResourceScanResourcesErrorBody](amazon_cloudformation/errors/list_resource_scan_resources_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_cloudformation/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudformation/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_stack_instance_resource_drifts(body: ActionListStackInstanceResourceDriftsRequest | ActionListStackInstanceResourceDriftsRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListStackInstanceResourceDriftsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns drift information for resources in a stack instance. ListStackInstanceResourceDrifts returns drift information for the most recent drift detection operation. If an operation is in progress, it may only return partial results.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_stack_instance_resource_drifts(
    ActionListStackInstanceResourceDriftsRequest(
        stack_set_name="some example string",
        stack_instance_account="some example string",
        stack_instance_region="some example string",
        operation_id="some example string",
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListStackInstanceResourceDriftsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_stack_instance_resource_drifts(
    ActionListStackInstanceResourceDriftsRequest(
        stack_set_name="some example string",
        stack_instance_account="some example string",
        stack_instance_region="some example string",
        operation_id="some example string",
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListStackInstanceResourceDriftsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionListStackInstanceResourceDriftsRequest](amazon_cloudformation/models/action_list_stack_instance_resource_drifts_request.py) \| [ActionListStackInstanceResourceDriftsRequestDict](amazon_cloudformation/models/action_list_stack_instance_resource_drifts_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudformation/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudformation/core/results.py)&#91;None, [ListStackInstanceResourceDriftsErrorBody](amazon_cloudformation/errors/list_stack_instance_resource_drifts_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListStackInstanceResourceDriftsErrorBody](amazon_cloudformation/errors/list_stack_instance_resource_drifts_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[RawError](amazon_cloudformation/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudformation/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_stack_refactor_actions(body: ActionListStackRefactorActionsRequest | ActionListStackRefactorActionsRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the stack refactor actions that will be taken after calling the ExecuteStackRefactor action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_stack_refactor_actions(
    ActionListStackRefactorActionsRequest(stack_refactor_id="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_stack_refactor_actions(
    ActionListStackRefactorActionsRequest(stack_refactor_id="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionListStackRefactorActionsRequest](amazon_cloudformation/models/action_list_stack_refactor_actions_request.py) \| [ActionListStackRefactorActionsRequestDict](amazon_cloudformation/models/action_list_stack_refactor_actions_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudformation/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudformation/core/results.py)&#91;None, [RawError](amazon_cloudformation/core/results.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[RawError](amazon_cloudformation/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_stack_set_auto_deployment_targets(body: ActionListStackSetAutoDeploymentTargetsRequest | ActionListStackSetAutoDeploymentTargetsRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListStackSetAutoDeploymentTargetsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns summary information about deployment targets for a StackSet.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_stack_set_auto_deployment_targets(
    ActionListStackSetAutoDeploymentTargetsRequest(stack_set_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListStackSetAutoDeploymentTargetsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_stack_set_auto_deployment_targets(
    ActionListStackSetAutoDeploymentTargetsRequest(stack_set_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListStackSetAutoDeploymentTargetsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionListStackSetAutoDeploymentTargetsRequest](amazon_cloudformation/models/action_list_stack_set_auto_deployment_targets_request.py) \| [ActionListStackSetAutoDeploymentTargetsRequestDict](amazon_cloudformation/models/action_list_stack_set_auto_deployment_targets_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudformation/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudformation/core/results.py)&#91;None, [ListStackSetAutoDeploymentTargetsErrorBody](amazon_cloudformation/errors/list_stack_set_auto_deployment_targets_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListStackSetAutoDeploymentTargetsErrorBody](amazon_cloudformation/errors/list_stack_set_auto_deployment_targets_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[RawError](amazon_cloudformation/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudformation/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_stack_set_operation_results(body: ActionListStackSetOperationResultsRequest | ActionListStackSetOperationResultsRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListStackSetOperationResultsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns summary information about the results of a StackSet operation. This API provides eventually consistent reads meaning it may take some time but will eventually return the most up-to-date data.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_stack_set_operation_results(
    ActionListStackSetOperationResultsRequest(stack_set_name="some example string", operation_id="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListStackSetOperationResultsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_stack_set_operation_results(
    ActionListStackSetOperationResultsRequest(stack_set_name="some example string", operation_id="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListStackSetOperationResultsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionListStackSetOperationResultsRequest](amazon_cloudformation/models/action_list_stack_set_operation_results_request.py) \| [ActionListStackSetOperationResultsRequestDict](amazon_cloudformation/models/action_list_stack_set_operation_results_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudformation/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudformation/core/results.py)&#91;None, [ListStackSetOperationResultsErrorBody](amazon_cloudformation/errors/list_stack_set_operation_results_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListStackSetOperationResultsErrorBody](amazon_cloudformation/errors/list_stack_set_operation_results_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[RawError](amazon_cloudformation/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudformation/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_type_registrations(body: ActionListTypeRegistrationsRequest | ActionListTypeRegistrationsRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListTypeRegistrationsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of registration tokens for the specified extension(s).

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_type_registrations(ActionListTypeRegistrationsRequest())
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTypeRegistrationsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_type_registrations(ActionListTypeRegistrationsRequest())
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTypeRegistrationsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionListTypeRegistrationsRequest](amazon_cloudformation/models/action_list_type_registrations_request.py) \| [ActionListTypeRegistrationsRequestDict](amazon_cloudformation/models/action_list_type_registrations_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudformation/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudformation/core/results.py)&#91;None, [ListTypeRegistrationsErrorBody](amazon_cloudformation/errors/list_type_registrations_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListTypeRegistrationsErrorBody](amazon_cloudformation/errors/list_type_registrations_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_cloudformation/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudformation/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_type_versions(body: ActionListTypeVersionsRequest | ActionListTypeVersionsRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListTypeVersionsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns summary information about the versions of an extension.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_type_versions(ActionListTypeVersionsRequest())
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTypeVersionsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_type_versions(ActionListTypeVersionsRequest())
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTypeVersionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionListTypeVersionsRequest](amazon_cloudformation/models/action_list_type_versions_request.py) \| [ActionListTypeVersionsRequestDict](amazon_cloudformation/models/action_list_type_versions_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudformation/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudformation/core/results.py)&#91;None, [ListTypeVersionsErrorBody](amazon_cloudformation/errors/list_type_versions_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListTypeVersionsErrorBody](amazon_cloudformation/errors/list_type_versions_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_cloudformation/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudformation/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def publish_type(body: ActionPublishTypeRequest | ActionPublishTypeRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, PublishTypeErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Publishes the specified extension to the CloudFormation registry as a public extension in this Region. Public extensions are available for use by all CloudFormation users. For more information about publishing extensions, see Publishing extensions to make them available for public use in the CloudFormation Command Line Interface (CLI) User Guide. To publish an extension, you must be registered as a publisher with CloudFormation. For more information, see RegisterPublisher.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.publish_type(ActionPublishTypeRequest())
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PublishTypeErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.publish_type(ActionPublishTypeRequest())
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PublishTypeErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionPublishTypeRequest](amazon_cloudformation/models/action_publish_type_request.py) \| [ActionPublishTypeRequestDict](amazon_cloudformation/models/action_publish_type_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudformation/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudformation/core/results.py)&#91;None, [PublishTypeErrorBody](amazon_cloudformation/errors/publish_type_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[PublishTypeErrorBody](amazon_cloudformation/errors/publish_type_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_cloudformation/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudformation/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def record_handler_progress(body: ActionRecordHandlerProgressRequest | ActionRecordHandlerProgressRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, RecordHandlerProgressErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Reports progress of a resource handler to CloudFormation. Reserved for use by the CloudFormation CLI. Don't use this API in your code.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.record_handler_progress(
    ActionRecordHandlerProgressRequest(
        bearer_token="some example string", operation_status=OperationStatusPending.PENDING
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RecordHandlerProgressErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.record_handler_progress(
    ActionRecordHandlerProgressRequest(
        bearer_token="some example string", operation_status=OperationStatusPending.PENDING
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RecordHandlerProgressErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionRecordHandlerProgressRequest](amazon_cloudformation/models/action_record_handler_progress_request.py) \| [ActionRecordHandlerProgressRequestDict](amazon_cloudformation/models/action_record_handler_progress_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudformation/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudformation/core/results.py)&#91;None, [RecordHandlerProgressErrorBody](amazon_cloudformation/errors/record_handler_progress_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[RecordHandlerProgressErrorBody](amazon_cloudformation/errors/record_handler_progress_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_cloudformation/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudformation/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def register_publisher(body: ActionRegisterPublisherRequest | ActionRegisterPublisherRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, RegisterPublisherErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Registers your account as a publisher of public extensions in the CloudFormation registry. Public extensions are available for use by all CloudFormation users. This publisher ID applies to your account in all Amazon Web Services Regions. For information about requirements for registering as a public extension publisher, see Prerequisite: Registering your account to publish CloudFormation extensions in the CloudFormation Command Line Interface (CLI) User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.register_publisher(ActionRegisterPublisherRequest())
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RegisterPublisherErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.register_publisher(ActionRegisterPublisherRequest())
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RegisterPublisherErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionRegisterPublisherRequest](amazon_cloudformation/models/action_register_publisher_request.py) \| [ActionRegisterPublisherRequestDict](amazon_cloudformation/models/action_register_publisher_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudformation/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudformation/core/results.py)&#91;None, [RegisterPublisherErrorBody](amazon_cloudformation/errors/register_publisher_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[RegisterPublisherErrorBody](amazon_cloudformation/errors/register_publisher_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_cloudformation/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudformation/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def rollback_stack(body: ActionRollbackStackRequest | ActionRollbackStackRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, RollbackStackErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

When specifying RollbackStack, you preserve the state of previously provisioned resources when an operation fails. You can check the status of the stack through the DescribeStacks operation. Rolls back the specified stack to the last known stable state from CREATE_FAILED or UPDATE_FAILED stack statuses. This operation will delete a stack if it doesn't contain a last known stable state. A last known stable state includes any status in a *_COMPLETE. This includes the following stack statuses. CREATE_COMPLETE UPDATE_COMPLETE UPDATE_ROLLBACK_COMPLETE IMPORT_COMPLETE IMPORT_ROLLBACK_COMPLETE

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.rollback_stack(
    ActionRollbackStackRequest(stack_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RollbackStackErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.rollback_stack(
    ActionRollbackStackRequest(stack_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RollbackStackErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionRollbackStackRequest](amazon_cloudformation/models/action_rollback_stack_request.py) \| [ActionRollbackStackRequestDict](amazon_cloudformation/models/action_rollback_stack_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudformation/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudformation/core/results.py)&#91;None, [RollbackStackErrorBody](amazon_cloudformation/errors/rollback_stack_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[RollbackStackErrorBody](amazon_cloudformation/errors/rollback_stack_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_cloudformation/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudformation/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def set_stack_policy(body: ActionSetStackPolicyRequest | ActionSetStackPolicyRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Sets a stack policy for a specified stack.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.set_stack_policy(
    ActionSetStackPolicyRequest(stack_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.operations.with_raw_response.set_stack_policy(
    ActionSetStackPolicyRequest(stack_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionSetStackPolicyRequest](amazon_cloudformation/models/action_set_stack_policy_request.py) \| [ActionSetStackPolicyRequestDict](amazon_cloudformation/models/action_set_stack_policy_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudformation/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudformation/core/results.py)&#91;None, [RawError](amazon_cloudformation/core/results.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[RawError](amazon_cloudformation/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def set_type_configuration(body: ActionSetTypeConfigurationRequest | ActionSetTypeConfigurationRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, SetTypeConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Specifies the configuration data for a CloudFormation extension, such as a resource or Hook, in the given account and Region. For more information, see Edit configuration data for extensions in your account in the CloudFormation User Guide. To view the current configuration data for an extension, refer to the ConfigurationSchema element of DescribeType. It's strongly recommended that you use dynamic references to restrict sensitive configuration definitions, such as third-party credentials. For more information, see Specify values stored in other services using dynamic references in the CloudFormation User Guide. For more information about setting the configuration data for resource types, see Defining the account-level configuration of an extension in the CloudFormation Command Line Interface (CLI) User Guide. For more information about setting the configuration data for Hooks, see the CloudFormation Hooks User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.set_type_configuration(
    ActionSetTypeConfigurationRequest(configuration="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SetTypeConfigurationErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.set_type_configuration(
    ActionSetTypeConfigurationRequest(configuration="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SetTypeConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionSetTypeConfigurationRequest](amazon_cloudformation/models/action_set_type_configuration_request.py) \| [ActionSetTypeConfigurationRequestDict](amazon_cloudformation/models/action_set_type_configuration_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudformation/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudformation/core/results.py)&#91;None, [SetTypeConfigurationErrorBody](amazon_cloudformation/errors/set_type_configuration_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[SetTypeConfigurationErrorBody](amazon_cloudformation/errors/set_type_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_cloudformation/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudformation/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def set_type_default_version(body: ActionSetTypeDefaultVersionRequest | ActionSetTypeDefaultVersionRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, SetTypeDefaultVersionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Specify the default version of an extension. The default version of an extension will be used in CloudFormation operations.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.set_type_default_version(ActionSetTypeDefaultVersionRequest())
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SetTypeDefaultVersionErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.set_type_default_version(ActionSetTypeDefaultVersionRequest())
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SetTypeDefaultVersionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionSetTypeDefaultVersionRequest](amazon_cloudformation/models/action_set_type_default_version_request.py) \| [ActionSetTypeDefaultVersionRequestDict](amazon_cloudformation/models/action_set_type_default_version_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudformation/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudformation/core/results.py)&#91;None, [SetTypeDefaultVersionErrorBody](amazon_cloudformation/errors/set_type_default_version_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[SetTypeDefaultVersionErrorBody](amazon_cloudformation/errors/set_type_default_version_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_cloudformation/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudformation/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def signal_resource(body: ActionSignalResourceRequest | ActionSignalResourceRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Sends a signal to the specified resource with a success or failure status. You can use the SignalResource operation in conjunction with a creation policy or update policy. CloudFormation doesn't proceed with a stack creation or update until resources receive the required number of signals or the timeout period is exceeded. The SignalResource operation is useful in cases where you want to send signals from anywhere other than an Amazon EC2 instance.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.signal_resource(
    ActionSignalResourceRequest(
        stack_name="some example string",
        logical_resource_id="some example string",
        unique_id="some example string",
        status=StatusSuccess.SUCCESS,
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.operations.with_raw_response.signal_resource(
    ActionSignalResourceRequest(
        stack_name="some example string",
        logical_resource_id="some example string",
        unique_id="some example string",
        status=StatusSuccess.SUCCESS,
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionSignalResourceRequest](amazon_cloudformation/models/action_signal_resource_request.py) \| [ActionSignalResourceRequestDict](amazon_cloudformation/models/action_signal_resource_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudformation/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudformation/core/results.py)&#91;None, [RawError](amazon_cloudformation/core/results.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[RawError](amazon_cloudformation/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_termination_protection(body: ActionUpdateTerminationProtectionRequest | ActionUpdateTerminationProtectionRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates termination protection for the specified stack. If a user attempts to delete a stack with termination protection enabled, the operation fails and the stack remains unchanged. For more information, see Protect a CloudFormation stack from being deleted in the CloudFormation User Guide. For nested stacks, termination protection is set on the root stack and can't be changed directly on the nested stack.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.update_termination_protection(
    ActionUpdateTerminationProtectionRequest(enable_termination_protection=True, stack_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.operations.with_raw_response.update_termination_protection(
    ActionUpdateTerminationProtectionRequest(enable_termination_protection=True, stack_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionUpdateTerminationProtectionRequest](amazon_cloudformation/models/action_update_termination_protection_request.py) \| [ActionUpdateTerminationProtectionRequestDict](amazon_cloudformation/models/action_update_termination_protection_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudformation/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudformation/core/results.py)&#91;None, [RawError](amazon_cloudformation/core/results.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[RawError](amazon_cloudformation/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

## ResourceScan

> Source: [ResourceScan](amazon_cloudformation/apis/resource_scan.py)

<details>
<summary><code>def describe_resource_scan(body: ActionDescribeResourceScanRequest | ActionDescribeResourceScanRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeResourceScanErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Describes details of a resource scan.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.resource_scan.with_raw_response.describe_resource_scan(
    ActionDescribeResourceScanRequest(resource_scan_id="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeResourceScanErrorBody
```

**Async**

```python
result = await async_client.resource_scan.with_raw_response.describe_resource_scan(
    ActionDescribeResourceScanRequest(resource_scan_id="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeResourceScanErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDescribeResourceScanRequest](amazon_cloudformation/models/action_describe_resource_scan_request.py) \| [ActionDescribeResourceScanRequestDict](amazon_cloudformation/models/action_describe_resource_scan_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudformation/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudformation/core/results.py)&#91;None, [DescribeResourceScanErrorBody](amazon_cloudformation/errors/describe_resource_scan_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeResourceScanErrorBody](amazon_cloudformation/errors/describe_resource_scan_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_cloudformation/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudformation/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_resource_scans(body: ActionListResourceScansRequest | ActionListResourceScansRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

List the resource scans from newest to oldest. By default it will return up to 10 resource scans.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.resource_scan.with_raw_response.list_resource_scans(ActionListResourceScansRequest())
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.resource_scan.with_raw_response.list_resource_scans(ActionListResourceScansRequest())
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionListResourceScansRequest](amazon_cloudformation/models/action_list_resource_scans_request.py) \| [ActionListResourceScansRequestDict](amazon_cloudformation/models/action_list_resource_scans_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudformation/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudformation/core/results.py)&#91;None, [RawError](amazon_cloudformation/core/results.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[RawError](amazon_cloudformation/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def start_resource_scan(body: ActionStartResourceScanRequest | ActionStartResourceScanRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, StartResourceScanErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Starts a scan of the resources in this account in this Region. You can the status of a scan using the ListResourceScans API action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.resource_scan.with_raw_response.start_resource_scan(ActionStartResourceScanRequest())
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartResourceScanErrorBody
```

**Async**

```python
result = await async_client.resource_scan.with_raw_response.start_resource_scan(ActionStartResourceScanRequest())
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartResourceScanErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionStartResourceScanRequest](amazon_cloudformation/models/action_start_resource_scan_request.py) \| [ActionStartResourceScanRequestDict](amazon_cloudformation/models/action_start_resource_scan_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudformation/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudformation/core/results.py)&#91;None, [StartResourceScanErrorBody](amazon_cloudformation/errors/start_resource_scan_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[StartResourceScanErrorBody](amazon_cloudformation/errors/start_resource_scan_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_cloudformation/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudformation/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Resources

> Source: [Resources](amazon_cloudformation/apis/resources.py)

<details>
<summary><code>def describe_stack_resources(body: ActionDescribeStackResourcesRequest | ActionDescribeStackResourcesRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns Amazon Web Services resource descriptions for running and deleted stacks. If StackName is specified, all the associated resources that are part of the stack are returned. If PhysicalResourceId is specified, the associated resources of the stack that the resource belongs to are returned. Only the first 100 resources will be returned. If your stack has more resources than this, you should use ListStackResources instead. For deleted stacks, DescribeStackResources returns resource information for up to 90 days after the stack has been deleted. You must specify either StackName or PhysicalResourceId, but not both. In addition, you can specify LogicalResourceId to filter the returned result. For more information about resources, the LogicalResourceId and PhysicalResourceId, see the CloudFormation User Guide. A ValidationError is returned if you specify both StackName and PhysicalResourceId in the same request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.resources.with_raw_response.describe_stack_resources(ActionDescribeStackResourcesRequest())
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.resources.with_raw_response.describe_stack_resources(ActionDescribeStackResourcesRequest())
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDescribeStackResourcesRequest](amazon_cloudformation/models/action_describe_stack_resources_request.py) \| [ActionDescribeStackResourcesRequestDict](amazon_cloudformation/models/action_describe_stack_resources_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudformation/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudformation/core/results.py)&#91;None, [RawError](amazon_cloudformation/core/results.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[RawError](amazon_cloudformation/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_stack_resources(body: ActionListStackResourcesRequest | ActionListStackResourcesRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns descriptions of all resources of the specified stack. For deleted stacks, ListStackResources returns resource information for up to 90 days after the stack has been deleted.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.resources.with_raw_response.list_stack_resources(
    ActionListStackResourcesRequest(stack_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.resources.with_raw_response.list_stack_resources(
    ActionListStackResourcesRequest(stack_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionListStackResourcesRequest](amazon_cloudformation/models/action_list_stack_resources_request.py) \| [ActionListStackResourcesRequestDict](amazon_cloudformation/models/action_list_stack_resources_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudformation/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudformation/core/results.py)&#91;None, [RawError](amazon_cloudformation/core/results.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[RawError](amazon_cloudformation/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

## StackInstanceApi

> Source: [StackInstanceApi](amazon_cloudformation/apis/stack_instance_api.py)

<details>
<summary><code>def create_stack_instances(body: ActionCreateStackInstancesRequest | ActionCreateStackInstancesRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateStackInstancesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates stack instances for the specified accounts, within the specified Amazon Web Services Regions. A stack instance refers to a stack in a specific account and Region. You must specify at least one value for either Accounts or DeploymentTargets, and you must specify at least one value for Regions. The maximum number of organizational unit (OUs) supported by a CreateStackInstances operation is 50. If you need more than 50, consider the following options: Batch processing: If you don't want to expose your OU hierarchy, split up the operations into multiple calls with less than 50 OUs each. Parent OU strategy: If you don't mind exposing the OU hierarchy, target a parent OU that contains all desired child OUs.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.stack_instance_api.with_raw_response.create_stack_instances(
    ActionCreateStackInstancesRequest(stack_set_name="some example string", regions=["some example string"])
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateStackInstancesErrorBody
```

**Async**

```python
result = await async_client.stack_instance_api.with_raw_response.create_stack_instances(
    ActionCreateStackInstancesRequest(stack_set_name="some example string", regions=["some example string"])
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateStackInstancesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionCreateStackInstancesRequest](amazon_cloudformation/models/action_create_stack_instances_request.py) \| [ActionCreateStackInstancesRequestDict](amazon_cloudformation/models/action_create_stack_instances_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudformation/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudformation/core/results.py)&#91;None, [CreateStackInstancesErrorBody](amazon_cloudformation/errors/create_stack_instances_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateStackInstancesErrorBody](amazon_cloudformation/errors/create_stack_instances_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 409 | <code>[RawError](amazon_cloudformation/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudformation/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_stack_instances(body: ActionDeleteStackInstancesRequest | ActionDeleteStackInstancesRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteStackInstancesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes stack instances for the specified accounts, in the specified Amazon Web Services Regions. The maximum number of organizational unit (OUs) supported by a DeleteStackInstances operation is 50. If you need more than 50, consider the following options: Batch processing: If you don't want to expose your OU hierarchy, split up the operations into multiple calls with less than 50 OUs each. Parent OU strategy: If you don't mind exposing the OU hierarchy, target a parent OU that contains all desired child OUs.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.stack_instance_api.with_raw_response.delete_stack_instances(
    ActionDeleteStackInstancesRequest(
        stack_set_name="some example string", regions=["some example string"], retain_stacks=True
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteStackInstancesErrorBody
```

**Async**

```python
result = await async_client.stack_instance_api.with_raw_response.delete_stack_instances(
    ActionDeleteStackInstancesRequest(
        stack_set_name="some example string", regions=["some example string"], retain_stacks=True
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteStackInstancesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDeleteStackInstancesRequest](amazon_cloudformation/models/action_delete_stack_instances_request.py) \| [ActionDeleteStackInstancesRequestDict](amazon_cloudformation/models/action_delete_stack_instances_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudformation/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudformation/core/results.py)&#91;None, [DeleteStackInstancesErrorBody](amazon_cloudformation/errors/delete_stack_instances_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteStackInstancesErrorBody](amazon_cloudformation/errors/delete_stack_instances_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 409 | <code>[RawError](amazon_cloudformation/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudformation/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_stack_instance(body: ActionDescribeStackInstanceRequest | ActionDescribeStackInstanceRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeStackInstanceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the stack instance that's associated with the specified StackSet, Amazon Web Services account, and Amazon Web Services Region. For a list of stack instances that are associated with a specific StackSet, use ListStackInstances.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.stack_instance_api.with_raw_response.describe_stack_instance(
    ActionDescribeStackInstanceRequest(
        stack_set_name="some example string",
        stack_instance_account="some example string",
        stack_instance_region="some example string",
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeStackInstanceErrorBody
```

**Async**

```python
result = await async_client.stack_instance_api.with_raw_response.describe_stack_instance(
    ActionDescribeStackInstanceRequest(
        stack_set_name="some example string",
        stack_instance_account="some example string",
        stack_instance_region="some example string",
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeStackInstanceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDescribeStackInstanceRequest](amazon_cloudformation/models/action_describe_stack_instance_request.py) \| [ActionDescribeStackInstanceRequestDict](amazon_cloudformation/models/action_describe_stack_instance_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudformation/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudformation/core/results.py)&#91;None, [DescribeStackInstanceErrorBody](amazon_cloudformation/errors/describe_stack_instance_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeStackInstanceErrorBody](amazon_cloudformation/errors/describe_stack_instance_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[RawError](amazon_cloudformation/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudformation/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_stack_instances(body: ActionListStackInstancesRequest | ActionListStackInstancesRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListStackInstancesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns summary information about stack instances that are associated with the specified StackSet. You can filter for stack instances that are associated with a specific Amazon Web Services account name or Region, or that have a specific status.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.stack_instance_api.with_raw_response.list_stack_instances(
    ActionListStackInstancesRequest(stack_set_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListStackInstancesErrorBody
```

**Async**

```python
result = await async_client.stack_instance_api.with_raw_response.list_stack_instances(
    ActionListStackInstancesRequest(stack_set_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListStackInstancesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionListStackInstancesRequest](amazon_cloudformation/models/action_list_stack_instances_request.py) \| [ActionListStackInstancesRequestDict](amazon_cloudformation/models/action_list_stack_instances_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudformation/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudformation/core/results.py)&#91;None, [ListStackInstancesErrorBody](amazon_cloudformation/errors/list_stack_instances_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListStackInstancesErrorBody](amazon_cloudformation/errors/list_stack_instances_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[RawError](amazon_cloudformation/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudformation/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_stack_instances(body: ActionUpdateStackInstancesRequest | ActionUpdateStackInstancesRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateStackInstancesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the parameter values for stack instances for the specified accounts, within the specified Amazon Web Services Regions. A stack instance refers to a stack in a specific account and Region. You can only update stack instances in Amazon Web Services Regions and accounts where they already exist; to create additional stack instances, use CreateStackInstances. During StackSet updates, any parameters overridden for a stack instance aren't updated, but retain their overridden value. You can only update the parameter values that are specified in the StackSet. To add or delete a parameter itself, use UpdateStackSet to update the StackSet template. If you add a parameter to a template, before you can override the parameter value specified in the StackSet you must first use UpdateStackSet to update all stack instances with the updated template and parameter value specified in the StackSet. Once a stack instance has been updated with the new parameter, you can then override the parameter value using UpdateStackInstances. The maximum number of organizational unit (OUs) supported by a UpdateStackInstances operation is 50. If you need more than 50, consider the following options: Batch pr

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.stack_instance_api.with_raw_response.update_stack_instances(
    ActionUpdateStackInstancesRequest(stack_set_name="some example string", regions=["some example string"])
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateStackInstancesErrorBody
```

**Async**

```python
result = await async_client.stack_instance_api.with_raw_response.update_stack_instances(
    ActionUpdateStackInstancesRequest(stack_set_name="some example string", regions=["some example string"])
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateStackInstancesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionUpdateStackInstancesRequest](amazon_cloudformation/models/action_update_stack_instances_request.py) \| [ActionUpdateStackInstancesRequestDict](amazon_cloudformation/models/action_update_stack_instances_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudformation/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudformation/core/results.py)&#91;None, [UpdateStackInstancesErrorBody](amazon_cloudformation/errors/update_stack_instances_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateStackInstancesErrorBody](amazon_cloudformation/errors/update_stack_instances_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 409 | <code>[RawError](amazon_cloudformation/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudformation/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## StackRefactor

> Source: [StackRefactor](amazon_cloudformation/apis/stack_refactor.py)

<details>
<summary><code>def create_stack_refactor(body: ActionCreateStackRefactorRequest | ActionCreateStackRefactorRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a refactor across multiple stacks, with the list of stacks and resources that are affected.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.stack_refactor.with_raw_response.create_stack_refactor(
    ActionCreateStackRefactorRequest(stack_definitions=[StackDefinition()])
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.stack_refactor.with_raw_response.create_stack_refactor(
    ActionCreateStackRefactorRequest(stack_definitions=[StackDefinition()])
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionCreateStackRefactorRequest](amazon_cloudformation/models/action_create_stack_refactor_request.py) \| [ActionCreateStackRefactorRequestDict](amazon_cloudformation/models/action_create_stack_refactor_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudformation/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudformation/core/results.py)&#91;None, [RawError](amazon_cloudformation/core/results.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[RawError](amazon_cloudformation/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_stack_refactor(body: ActionDescribeStackRefactorRequest | ActionDescribeStackRefactorRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeStackRefactorErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Describes the stack refactor status.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.stack_refactor.with_raw_response.describe_stack_refactor(
    ActionDescribeStackRefactorRequest(stack_refactor_id="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeStackRefactorErrorBody
```

**Async**

```python
result = await async_client.stack_refactor.with_raw_response.describe_stack_refactor(
    ActionDescribeStackRefactorRequest(stack_refactor_id="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeStackRefactorErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDescribeStackRefactorRequest](amazon_cloudformation/models/action_describe_stack_refactor_request.py) \| [ActionDescribeStackRefactorRequestDict](amazon_cloudformation/models/action_describe_stack_refactor_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudformation/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudformation/core/results.py)&#91;None, [DescribeStackRefactorErrorBody](amazon_cloudformation/errors/describe_stack_refactor_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeStackRefactorErrorBody](amazon_cloudformation/errors/describe_stack_refactor_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[RawError](amazon_cloudformation/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudformation/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def execute_stack_refactor(body: ActionExecuteStackRefactorRequest | ActionExecuteStackRefactorRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Executes the stack refactor operation.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.stack_refactor.with_raw_response.execute_stack_refactor(
    ActionExecuteStackRefactorRequest(stack_refactor_id="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.stack_refactor.with_raw_response.execute_stack_refactor(
    ActionExecuteStackRefactorRequest(stack_refactor_id="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionExecuteStackRefactorRequest](amazon_cloudformation/models/action_execute_stack_refactor_request.py) \| [ActionExecuteStackRefactorRequestDict](amazon_cloudformation/models/action_execute_stack_refactor_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudformation/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudformation/core/results.py)&#91;None, [RawError](amazon_cloudformation/core/results.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[RawError](amazon_cloudformation/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_stack_refactors(body: ActionListStackRefactorsRequest | ActionListStackRefactorsRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists all account stack refactor operations and their statuses.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.stack_refactor.with_raw_response.list_stack_refactors(ActionListStackRefactorsRequest())
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.stack_refactor.with_raw_response.list_stack_refactors(ActionListStackRefactorsRequest())
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionListStackRefactorsRequest](amazon_cloudformation/models/action_list_stack_refactors_request.py) \| [ActionListStackRefactorsRequestDict](amazon_cloudformation/models/action_list_stack_refactors_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudformation/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudformation/core/results.py)&#91;None, [RawError](amazon_cloudformation/core/results.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[RawError](amazon_cloudformation/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

## StackSetApi

> Source: [StackSetApi](amazon_cloudformation/apis/stack_set_api.py)

<details>
<summary><code>def create_stack_set(body: ActionCreateStackSetRequest | ActionCreateStackSetRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateStackSetErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a StackSet.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.stack_set_api.with_raw_response.create_stack_set(
    ActionCreateStackSetRequest(stack_set_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateStackSetErrorBody
```

**Async**

```python
result = await async_client.stack_set_api.with_raw_response.create_stack_set(
    ActionCreateStackSetRequest(stack_set_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateStackSetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionCreateStackSetRequest](amazon_cloudformation/models/action_create_stack_set_request.py) \| [ActionCreateStackSetRequestDict](amazon_cloudformation/models/action_create_stack_set_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudformation/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudformation/core/results.py)&#91;None, [CreateStackSetErrorBody](amazon_cloudformation/errors/create_stack_set_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateStackSetErrorBody](amazon_cloudformation/errors/create_stack_set_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 409 | <code>[RawError](amazon_cloudformation/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudformation/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_stack_set(body: ActionDeleteStackSetRequest | ActionDeleteStackSetRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteStackSetErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a StackSet. Before you can delete a StackSet, all its member stack instances must be deleted. For more information about how to complete this, see DeleteStackInstances.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.stack_set_api.with_raw_response.delete_stack_set(
    ActionDeleteStackSetRequest(stack_set_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteStackSetErrorBody
```

**Async**

```python
result = await async_client.stack_set_api.with_raw_response.delete_stack_set(
    ActionDeleteStackSetRequest(stack_set_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteStackSetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDeleteStackSetRequest](amazon_cloudformation/models/action_delete_stack_set_request.py) \| [ActionDeleteStackSetRequestDict](amazon_cloudformation/models/action_delete_stack_set_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudformation/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudformation/core/results.py)&#91;None, [DeleteStackSetErrorBody](amazon_cloudformation/errors/delete_stack_set_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteStackSetErrorBody](amazon_cloudformation/errors/delete_stack_set_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 409 | <code>[RawError](amazon_cloudformation/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudformation/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_stack_set(body: ActionDescribeStackSetRequest | ActionDescribeStackSetRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeStackSetErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the description of the specified StackSet. This API provides strongly consistent reads meaning it will always return the most up-to-date data.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.stack_set_api.with_raw_response.describe_stack_set(
    ActionDescribeStackSetRequest(stack_set_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeStackSetErrorBody
```

**Async**

```python
result = await async_client.stack_set_api.with_raw_response.describe_stack_set(
    ActionDescribeStackSetRequest(stack_set_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeStackSetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDescribeStackSetRequest](amazon_cloudformation/models/action_describe_stack_set_request.py) \| [ActionDescribeStackSetRequestDict](amazon_cloudformation/models/action_describe_stack_set_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudformation/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudformation/core/results.py)&#91;None, [DescribeStackSetErrorBody](amazon_cloudformation/errors/describe_stack_set_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeStackSetErrorBody](amazon_cloudformation/errors/describe_stack_set_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[RawError](amazon_cloudformation/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudformation/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_stack_sets(body: ActionListStackSetsRequest | ActionListStackSetsRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns summary information about StackSets that are associated with the user. This API provides strongly consistent reads meaning it will always return the most up-to-date data. [Self-managed permissions] If you set the CallAs parameter to SELF while signed in to your Amazon Web Services account, ListStackSets returns all self-managed StackSets in your Amazon Web Services account. [Service-managed permissions] If you set the CallAs parameter to SELF while signed in to the organization's management account, ListStackSets returns all StackSets in the management account. [Service-managed permissions] If you set the CallAs parameter to DELEGATED_ADMIN while signed in to your member account, ListStackSets returns all StackSets with service-managed permissions in the management account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.stack_set_api.with_raw_response.list_stack_sets(ActionListStackSetsRequest())
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.stack_set_api.with_raw_response.list_stack_sets(ActionListStackSetsRequest())
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionListStackSetsRequest](amazon_cloudformation/models/action_list_stack_sets_request.py) \| [ActionListStackSetsRequestDict](amazon_cloudformation/models/action_list_stack_sets_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudformation/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudformation/core/results.py)&#91;None, [RawError](amazon_cloudformation/core/results.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[RawError](amazon_cloudformation/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_stack_set(body: ActionUpdateStackSetRequest | ActionUpdateStackSetRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateStackSetErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the StackSet and associated stack instances in the specified accounts and Amazon Web Services Regions. Even if the StackSet operation created by updating the StackSet fails (completely or partially, below or above a specified failure tolerance), the StackSet is updated with your changes. Subsequent CreateStackInstances calls on the specified StackSet use the updated StackSet. The maximum number of organizational unit (OUs) supported by a UpdateStackSet operation is 50. If you need more than 50, consider the following options: Batch processing: If you don't want to expose your OU hierarchy, split up the operations into multiple calls with less than 50 OUs each. Parent OU strategy: If you don't mind exposing the OU hierarchy, target a parent OU that contains all desired child OUs.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.stack_set_api.with_raw_response.update_stack_set(
    ActionUpdateStackSetRequest(stack_set_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateStackSetErrorBody
```

**Async**

```python
result = await async_client.stack_set_api.with_raw_response.update_stack_set(
    ActionUpdateStackSetRequest(stack_set_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateStackSetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionUpdateStackSetRequest](amazon_cloudformation/models/action_update_stack_set_request.py) \| [ActionUpdateStackSetRequestDict](amazon_cloudformation/models/action_update_stack_set_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudformation/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudformation/core/results.py)&#91;None, [UpdateStackSetErrorBody](amazon_cloudformation/errors/update_stack_set_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateStackSetErrorBody](amazon_cloudformation/errors/update_stack_set_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 409 | <code>[RawError](amazon_cloudformation/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudformation/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## StackSetOperationApi

> Source: [StackSetOperationApi](amazon_cloudformation/apis/stack_set_operation_api.py)

<details>
<summary><code>def describe_stack_set_operation(body: ActionDescribeStackSetOperationRequest | ActionDescribeStackSetOperationRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeStackSetOperationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the description of the specified StackSet operation. This API provides strongly consistent reads meaning it will always return the most up-to-date data.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.stack_set_operation_api.with_raw_response.describe_stack_set_operation(
    ActionDescribeStackSetOperationRequest(stack_set_name="some example string", operation_id="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeStackSetOperationErrorBody
```

**Async**

```python
result = await async_client.stack_set_operation_api.with_raw_response.describe_stack_set_operation(
    ActionDescribeStackSetOperationRequest(stack_set_name="some example string", operation_id="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeStackSetOperationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDescribeStackSetOperationRequest](amazon_cloudformation/models/action_describe_stack_set_operation_request.py) \| [ActionDescribeStackSetOperationRequestDict](amazon_cloudformation/models/action_describe_stack_set_operation_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudformation/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudformation/core/results.py)&#91;None, [DescribeStackSetOperationErrorBody](amazon_cloudformation/errors/describe_stack_set_operation_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeStackSetOperationErrorBody](amazon_cloudformation/errors/describe_stack_set_operation_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[RawError](amazon_cloudformation/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudformation/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_stack_set_operations(body: ActionListStackSetOperationsRequest | ActionListStackSetOperationsRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListStackSetOperationsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns summary information about operations performed on a StackSet. This API provides eventually consistent reads meaning it may take some time but will eventually return the most up-to-date data.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.stack_set_operation_api.with_raw_response.list_stack_set_operations(
    ActionListStackSetOperationsRequest(stack_set_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListStackSetOperationsErrorBody
```

**Async**

```python
result = await async_client.stack_set_operation_api.with_raw_response.list_stack_set_operations(
    ActionListStackSetOperationsRequest(stack_set_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListStackSetOperationsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionListStackSetOperationsRequest](amazon_cloudformation/models/action_list_stack_set_operations_request.py) \| [ActionListStackSetOperationsRequestDict](amazon_cloudformation/models/action_list_stack_set_operations_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudformation/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudformation/core/results.py)&#91;None, [ListStackSetOperationsErrorBody](amazon_cloudformation/errors/list_stack_set_operations_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListStackSetOperationsErrorBody](amazon_cloudformation/errors/list_stack_set_operations_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[RawError](amazon_cloudformation/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudformation/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def stop_stack_set_operation(body: ActionStopStackSetOperationRequest | ActionStopStackSetOperationRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, StopStackSetOperationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Stops an in-progress operation on a StackSet and its associated stack instances. StackSets will cancel all the unstarted stack instance deployments and wait for those are in-progress to complete.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.stack_set_operation_api.with_raw_response.stop_stack_set_operation(
    ActionStopStackSetOperationRequest(stack_set_name="some example string", operation_id="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StopStackSetOperationErrorBody
```

**Async**

```python
result = await async_client.stack_set_operation_api.with_raw_response.stop_stack_set_operation(
    ActionStopStackSetOperationRequest(stack_set_name="some example string", operation_id="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StopStackSetOperationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionStopStackSetOperationRequest](amazon_cloudformation/models/action_stop_stack_set_operation_request.py) \| [ActionStopStackSetOperationRequestDict](amazon_cloudformation/models/action_stop_stack_set_operation_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudformation/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudformation/core/results.py)&#91;None, [StopStackSetOperationErrorBody](amazon_cloudformation/errors/stop_stack_set_operation_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[StopStackSetOperationErrorBody](amazon_cloudformation/errors/stop_stack_set_operation_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_cloudformation/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudformation/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Stacks

> Source: [Stacks](amazon_cloudformation/apis/stacks.py)

<details>
<summary><code>def create_stack(body: ActionCreateStackRequest | ActionCreateStackRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateStackErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a stack as specified in the template. After the call completes successfully, the stack creation starts. You can check the status of the stack through the DescribeStacks operation. For more information about creating a stack and monitoring stack progress, see Managing Amazon Web Services resources as a single unit with CloudFormation stacks in the CloudFormation User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.stacks.with_raw_response.create_stack(ActionCreateStackRequest(stack_name="some example string"))
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateStackErrorBody
```

**Async**

```python
result = await async_client.stacks.with_raw_response.create_stack(
    ActionCreateStackRequest(stack_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateStackErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionCreateStackRequest](amazon_cloudformation/models/action_create_stack_request.py) \| [ActionCreateStackRequestDict](amazon_cloudformation/models/action_create_stack_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudformation/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudformation/core/results.py)&#91;None, [CreateStackErrorBody](amazon_cloudformation/errors/create_stack_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateStackErrorBody](amazon_cloudformation/errors/create_stack_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_cloudformation/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudformation/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_stack(body: ActionDeleteStackRequest | ActionDeleteStackRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteStackErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a specified stack. Once the call completes successfully, stack deletion starts. Deleted stacks don't show up in the DescribeStacks operation if the deletion has been completed successfully. For more information about deleting a stack, see Delete a stack from the CloudFormation console in the CloudFormation User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.stacks.with_raw_response.delete_stack(ActionDeleteStackRequest(stack_name="some example string"))
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteStackErrorBody
```

**Async**

```python
result = await async_client.stacks.with_raw_response.delete_stack(
    ActionDeleteStackRequest(stack_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteStackErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDeleteStackRequest](amazon_cloudformation/models/action_delete_stack_request.py) \| [ActionDeleteStackRequestDict](amazon_cloudformation/models/action_delete_stack_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudformation/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudformation/core/results.py)&#91;None, [DeleteStackErrorBody](amazon_cloudformation/errors/delete_stack_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteStackErrorBody](amazon_cloudformation/errors/delete_stack_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_cloudformation/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudformation/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_stacks(body: ActionDescribeStacksRequest | ActionDescribeStacksRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the description for the specified stack; if no stack name was specified, then it returns the description for all the stacks created. For more information about a stack's event history, see Understand CloudFormation stack creation events in the CloudFormation User Guide. If the stack doesn't exist, a ValidationError is returned.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.stacks.with_raw_response.describe_stacks(ActionDescribeStacksRequest())
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.stacks.with_raw_response.describe_stacks(ActionDescribeStacksRequest())
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDescribeStacksRequest](amazon_cloudformation/models/action_describe_stacks_request.py) \| [ActionDescribeStacksRequestDict](amazon_cloudformation/models/action_describe_stacks_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudformation/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudformation/core/results.py)&#91;None, [RawError](amazon_cloudformation/core/results.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[RawError](amazon_cloudformation/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def import_stacks_to_stack_set(body: ActionImportStacksToStackSetRequest | ActionImportStacksToStackSetRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ImportStacksToStackSetErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Import existing stacks into a new StackSets. Use the stack import operation to import up to 10 stacks into a new StackSet in the same account as the source stack or in a different administrator account and Region, by specifying the stack ID of the stack you intend to import.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.stacks.with_raw_response.import_stacks_to_stack_set(
    ActionImportStacksToStackSetRequest(stack_set_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ImportStacksToStackSetErrorBody
```

**Async**

```python
result = await async_client.stacks.with_raw_response.import_stacks_to_stack_set(
    ActionImportStacksToStackSetRequest(stack_set_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ImportStacksToStackSetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionImportStacksToStackSetRequest](amazon_cloudformation/models/action_import_stacks_to_stack_set_request.py) \| [ActionImportStacksToStackSetRequestDict](amazon_cloudformation/models/action_import_stacks_to_stack_set_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudformation/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudformation/core/results.py)&#91;None, [ImportStacksToStackSetErrorBody](amazon_cloudformation/errors/import_stacks_to_stack_set_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ImportStacksToStackSetErrorBody](amazon_cloudformation/errors/import_stacks_to_stack_set_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 409 | <code>[RawError](amazon_cloudformation/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudformation/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_stacks(body: ActionListStacksRequest | ActionListStacksRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the summary information for stacks whose status matches the specified StackStatusFilter. Summary information for stacks that have been deleted is kept for 90 days after the stack is deleted. If no StackStatusFilter is specified, summary information for all stacks is returned (including existing stacks and stacks that have been deleted).

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.stacks.with_raw_response.list_stacks(ActionListStacksRequest())
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.stacks.with_raw_response.list_stacks(ActionListStacksRequest())
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionListStacksRequest](amazon_cloudformation/models/action_list_stacks_request.py) \| [ActionListStacksRequestDict](amazon_cloudformation/models/action_list_stacks_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudformation/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudformation/core/results.py)&#91;None, [RawError](amazon_cloudformation/core/results.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[RawError](amazon_cloudformation/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_stack(body: ActionUpdateStackRequest | ActionUpdateStackRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateStackErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates a stack as specified in the template. After the call completes successfully, the stack update starts. You can check the status of the stack through the DescribeStacks action. To get a copy of the template for an existing stack, you can use the GetTemplate action. For more information about updating a stack and monitoring the progress of the update, see Managing Amazon Web Services resources as a single unit with CloudFormation stacks in the CloudFormation User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.stacks.with_raw_response.update_stack(ActionUpdateStackRequest(stack_name="some example string"))
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateStackErrorBody
```

**Async**

```python
result = await async_client.stacks.with_raw_response.update_stack(
    ActionUpdateStackRequest(stack_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateStackErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionUpdateStackRequest](amazon_cloudformation/models/action_update_stack_request.py) \| [ActionUpdateStackRequestDict](amazon_cloudformation/models/action_update_stack_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudformation/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudformation/core/results.py)&#91;None, [UpdateStackErrorBody](amazon_cloudformation/errors/update_stack_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateStackErrorBody](amazon_cloudformation/errors/update_stack_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_cloudformation/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudformation/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Templates

> Source: [Templates](amazon_cloudformation/apis/templates.py)

<details>
<summary><code>def get_template(body: ActionGetTemplateRequest | ActionGetTemplateRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetTemplateErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the template body for a specified stack. You can get the template for running or deleted stacks. For deleted stacks, GetTemplate returns the template for up to 90 days after the stack has been deleted. If the template doesn't exist, a ValidationError is returned.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.templates.with_raw_response.get_template(ActionGetTemplateRequest())
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetTemplateErrorBody
```

**Async**

```python
result = await async_client.templates.with_raw_response.get_template(ActionGetTemplateRequest())
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetTemplateErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionGetTemplateRequest](amazon_cloudformation/models/action_get_template_request.py) \| [ActionGetTemplateRequestDict](amazon_cloudformation/models/action_get_template_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudformation/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudformation/core/results.py)&#91;None, [GetTemplateErrorBody](amazon_cloudformation/errors/get_template_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetTemplateErrorBody](amazon_cloudformation/errors/get_template_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[RawError](amazon_cloudformation/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudformation/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_template_summary2(body: ActionGetTemplateSummaryRequest | ActionGetTemplateSummaryRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetTemplateSummary2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about a new or existing template. The GetTemplateSummary action is useful for viewing parameter information, such as default parameter values and parameter types, before you create or update a stack or StackSet. You can use the GetTemplateSummary action when you submit a template, or you can get template information for a StackSet, or a running or deleted stack. For deleted stacks, GetTemplateSummary returns the template information for up to 90 days after the stack has been deleted. If the template doesn't exist, a ValidationError is returned.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.templates.with_raw_response.get_template_summary2(ActionGetTemplateSummaryRequest())
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetTemplateSummary2ErrorBody
```

**Async**

```python
result = await async_client.templates.with_raw_response.get_template_summary2(ActionGetTemplateSummaryRequest())
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetTemplateSummary2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionGetTemplateSummaryRequest](amazon_cloudformation/models/action_get_template_summary_request.py) \| [ActionGetTemplateSummaryRequestDict](amazon_cloudformation/models/action_get_template_summary_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudformation/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudformation/core/results.py)&#91;None, [GetTemplateSummary2ErrorBody](amazon_cloudformation/errors/get_template_summary2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetTemplateSummary2ErrorBody](amazon_cloudformation/errors/get_template_summary2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[RawError](amazon_cloudformation/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudformation/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def validate_template(body: ActionValidateTemplateRequest | ActionValidateTemplateRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Validates a specified template. CloudFormation first checks if the template is valid JSON. If it isn't, CloudFormation checks if the template is valid YAML. If both these checks fail, CloudFormation returns a template validation error.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.templates.with_raw_response.validate_template(ActionValidateTemplateRequest())
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.templates.with_raw_response.validate_template(ActionValidateTemplateRequest())
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionValidateTemplateRequest](amazon_cloudformation/models/action_validate_template_request.py) \| [ActionValidateTemplateRequestDict](amazon_cloudformation/models/action_validate_template_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudformation/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudformation/core/results.py)&#91;None, [RawError](amazon_cloudformation/core/results.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[RawError](amazon_cloudformation/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

## TypeApi

> Source: [TypeApi](amazon_cloudformation/apis/type_api.py)

<details>
<summary><code>def deregister_type(body: ActionDeregisterTypeRequest | ActionDeregisterTypeRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeregisterTypeErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Marks an extension or extension version as DEPRECATED in the CloudFormation registry, removing it from active use. Deprecated extensions or extension versions cannot be used in CloudFormation operations. To deregister an entire extension, you must individually deregister all active versions of that extension. If an extension has only a single active version, deregistering that version results in the extension itself being deregistered and marked as deprecated in the registry. You can't deregister the default version of an extension if there are other active version of that extension. If you do deregister the default version of an extension, the extension type itself is deregistered as well and marked as deprecated. To view the deprecation status of an extension or extension version, use DescribeType. For more information, see Remove third-party private extensions from your account in the CloudFormation User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.type_api.with_raw_response.deregister_type(ActionDeregisterTypeRequest())
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeregisterTypeErrorBody
```

**Async**

```python
result = await async_client.type_api.with_raw_response.deregister_type(ActionDeregisterTypeRequest())
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeregisterTypeErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDeregisterTypeRequest](amazon_cloudformation/models/action_deregister_type_request.py) \| [ActionDeregisterTypeRequestDict](amazon_cloudformation/models/action_deregister_type_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudformation/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudformation/core/results.py)&#91;None, [DeregisterTypeErrorBody](amazon_cloudformation/errors/deregister_type_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeregisterTypeErrorBody](amazon_cloudformation/errors/deregister_type_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_cloudformation/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudformation/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_type(body: ActionDescribeTypeRequest | ActionDescribeTypeRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeTypeErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns detailed information about an extension from the CloudFormation registry in your current account and Region. If you specify a VersionId, DescribeType returns information about that specific extension version. Otherwise, it returns information about the default extension version. For more information, see Edit configuration data for extensions in your account in the CloudFormation User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.type_api.with_raw_response.describe_type(ActionDescribeTypeRequest())
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeTypeErrorBody
```

**Async**

```python
result = await async_client.type_api.with_raw_response.describe_type(ActionDescribeTypeRequest())
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeTypeErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDescribeTypeRequest](amazon_cloudformation/models/action_describe_type_request.py) \| [ActionDescribeTypeRequestDict](amazon_cloudformation/models/action_describe_type_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudformation/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudformation/core/results.py)&#91;None, [DescribeTypeErrorBody](amazon_cloudformation/errors/describe_type_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeTypeErrorBody](amazon_cloudformation/errors/describe_type_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_cloudformation/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudformation/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_types(body: ActionListTypesRequest | ActionListTypesRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListTypesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns summary information about all extensions, including your private resource types, modules, and Hooks as well as all public extensions from Amazon Web Services and third-party publishers.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.type_api.with_raw_response.list_types(ActionListTypesRequest())
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTypesErrorBody
```

**Async**

```python
result = await async_client.type_api.with_raw_response.list_types(ActionListTypesRequest())
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTypesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionListTypesRequest](amazon_cloudformation/models/action_list_types_request.py) \| [ActionListTypesRequestDict](amazon_cloudformation/models/action_list_types_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudformation/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudformation/core/results.py)&#91;None, [ListTypesErrorBody](amazon_cloudformation/errors/list_types_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListTypesErrorBody](amazon_cloudformation/errors/list_types_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_cloudformation/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudformation/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def register_type(body: ActionRegisterTypeRequest | ActionRegisterTypeRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, RegisterTypeErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Registers an extension with the CloudFormation service. Registering an extension makes it available for use in CloudFormation templates in your Amazon Web Services account, and includes: Validating the extension schema. Determining which handlers, if any, have been specified for the extension. Making the extension available for use in your account. For more information about how to develop extensions and ready them for registration, see Creating resource types using the CloudFormation CLI in the CloudFormation Command Line Interface (CLI) User Guide. You can have a maximum of 50 resource extension versions registered at a time. This maximum is per account and per Region. Use DeregisterType to deregister specific extension versions if necessary. Once you have initiated a registration request using RegisterType, you can use DescribeTypeRegistration to monitor the progress of the registration request. Once you have registered a private extension in your account and Region, use SetTypeConfiguration to specify configuration properties for the extension. For more information, see Edit configuration data for extensions in your account in the CloudFormation User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.type_api.with_raw_response.register_type(
    ActionRegisterTypeRequest(type_name="some example string", schema_handler_package="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RegisterTypeErrorBody
```

**Async**

```python
result = await async_client.type_api.with_raw_response.register_type(
    ActionRegisterTypeRequest(type_name="some example string", schema_handler_package="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RegisterTypeErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionRegisterTypeRequest](amazon_cloudformation/models/action_register_type_request.py) \| [ActionRegisterTypeRequestDict](amazon_cloudformation/models/action_register_type_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudformation/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudformation/core/results.py)&#91;None, [RegisterTypeErrorBody](amazon_cloudformation/errors/register_type_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[RegisterTypeErrorBody](amazon_cloudformation/errors/register_type_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_cloudformation/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudformation/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def test_type(body: ActionTestTypeRequest | ActionTestTypeRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, TestTypeErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Tests a registered extension to make sure it meets all necessary requirements for being published in the CloudFormation registry. For resource types, this includes passing all contracts tests defined for the type. For modules, this includes determining if the module's model meets all necessary requirements. For more information, see Testing your public extension before publishing in the CloudFormation Command Line Interface (CLI) User Guide. If you don't specify a version, CloudFormation uses the default version of the extension in your account and Region for testing. To perform testing, CloudFormation assumes the execution role specified when the type was registered. For more information, see RegisterType. Once you've initiated testing on an extension using TestType, you can pass the returned TypeVersionArn into DescribeType to monitor the current test status and test status description for the extension. An extension must have a test status of PASSED before it can be published. For more information, see Publishing extensions to make them available for public use in the CloudFormation Command Line Interface (CLI) User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.type_api.with_raw_response.test_type(ActionTestTypeRequest())
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TestTypeErrorBody
```

**Async**

```python
result = await async_client.type_api.with_raw_response.test_type(ActionTestTypeRequest())
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TestTypeErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionTestTypeRequest](amazon_cloudformation/models/action_test_type_request.py) \| [ActionTestTypeRequestDict](amazon_cloudformation/models/action_test_type_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudformation/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudformation/core/results.py)&#91;None, [TestTypeErrorBody](amazon_cloudformation/errors/test_type_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[TestTypeErrorBody](amazon_cloudformation/errors/test_type_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_cloudformation/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudformation/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

