# Raw Reference

**Raw** endpoints, reached through `with_raw_response`, return `ApiResult[T, E]` and never raise for an API error. For the parsed endpoints, see [API Reference](api-reference.md).

> Source: [AmazonNetworkFirewallClient](amazon_network_firewall/client.py)

## AwsNetworkFirewall

> Source: [AwsNetworkFirewall](amazon_network_firewall/apis/aws_network_firewall.py)

<details>
<summary><code>def associate_firewall_policy(x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, AssociateFirewallPolicyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Associates a FirewallPolicy to a Firewall. A firewall policy defines how to monitor and manage your VPC network traffic, using a collection of inspection rule groups and other settings. Each firewall requires one firewall policy association, and you can use the same firewall policy for multiple firewalls.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_network_firewall.with_raw_response.associate_firewall_policy(
    XAmzTarget.NETWORK_FIREWALL_20201112_ASSOCIATE_FIREWALL_POLICY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AssociateFirewallPolicyErrorBody
```

**Async**

```python
result = await async_client.aws_network_firewall.with_raw_response.associate_firewall_policy(
    XAmzTarget.NETWORK_FIREWALL_20201112_ASSOCIATE_FIREWALL_POLICY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AssociateFirewallPolicyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetOrStr](amazon_network_firewall/models/enums/x_amz_target.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_network_firewall/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_network_firewall/core/results.py)&#91;None, [AssociateFirewallPolicyErrorBody](amazon_network_firewall/errors/associate_firewall_policy_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[AssociateFirewallPolicyErrorBody](amazon_network_firewall/errors/associate_firewall_policy_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_network_firewall/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_network_firewall/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def associate_subnets(x_amz_target: XAmzTargetAssociateSubnetsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, AssociateSubnetsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Associates the specified subnets in the Amazon VPC to the firewall. You can specify one subnet for each of the Availability Zones that the VPC spans. This request creates an Network Firewall firewall endpoint in each of the subnets. To enable the firewall's protections, you must also modify the VPC's route tables for each subnet's Availability Zone, to redirect the traffic that's coming into and going out of the zone through the firewall endpoint.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_network_firewall.with_raw_response.associate_subnets(
    XAmzTargetAssociateSubnets.NETWORK_FIREWALL_20201112_ASSOCIATE_SUBNETS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AssociateSubnetsErrorBody
```

**Async**

```python
result = await async_client.aws_network_firewall.with_raw_response.associate_subnets(
    XAmzTargetAssociateSubnets.NETWORK_FIREWALL_20201112_ASSOCIATE_SUBNETS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AssociateSubnetsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAssociateSubnetsOrStr](amazon_network_firewall/models/enums/x_amz_target_associate_subnets.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_network_firewall/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_network_firewall/core/results.py)&#91;None, [AssociateSubnetsErrorBody](amazon_network_firewall/errors/associate_subnets_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[AssociateSubnetsErrorBody](amazon_network_firewall/errors/associate_subnets_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_network_firewall/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_network_firewall/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_firewall(x_amz_target: XAmzTargetCreateFirewallOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateFirewallErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates an Network Firewall Firewall and accompanying FirewallStatus for a VPC. The firewall defines the configuration settings for an Network Firewall firewall. The settings that you can define at creation include the firewall policy, the subnets in your VPC to use for the firewall endpoints, and any tags that are attached to the firewall Amazon Web Services resource. After you create a firewall, you can provide additional settings, like the logging configuration. To update the settings for a firewall, you use the operations that apply to the settings themselves, for example UpdateLoggingConfiguration, AssociateSubnets, and UpdateFirewallDeleteProtection. To manage a firewall's tags, use the standard Amazon Web Services resource tagging operations, ListTagsForResource, TagResource, and UntagResource. To retrieve information about firewalls, use ListFirewalls and DescribeFirewall. To generate a report on the last 30 days of traffic monitored by a firewall, use StartAnalysisReport.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_network_firewall.with_raw_response.create_firewall(
    XAmzTargetCreateFirewall.NETWORK_FIREWALL_20201112_CREATE_FIREWALL
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateFirewallErrorBody
```

**Async**

```python
result = await async_client.aws_network_firewall.with_raw_response.create_firewall(
    XAmzTargetCreateFirewall.NETWORK_FIREWALL_20201112_CREATE_FIREWALL
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateFirewallErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetCreateFirewallOrStr](amazon_network_firewall/models/enums/x_amz_target_create_firewall.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_network_firewall/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_network_firewall/core/results.py)&#91;None, [CreateFirewallErrorBody](amazon_network_firewall/errors/create_firewall_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateFirewallErrorBody](amazon_network_firewall/errors/create_firewall_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_network_firewall/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_network_firewall/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_firewall_policy(x_amz_target: XAmzTargetCreateFirewallPolicyOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateFirewallPolicyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates the firewall policy for the firewall according to the specifications. An Network Firewall firewall policy defines the behavior of a firewall, in a collection of stateless and stateful rule groups and other settings. You can use one firewall policy for multiple firewalls.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_network_firewall.with_raw_response.create_firewall_policy(
    XAmzTargetCreateFirewallPolicy.NETWORK_FIREWALL_20201112_CREATE_FIREWALL_POLICY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateFirewallPolicyErrorBody
```

**Async**

```python
result = await async_client.aws_network_firewall.with_raw_response.create_firewall_policy(
    XAmzTargetCreateFirewallPolicy.NETWORK_FIREWALL_20201112_CREATE_FIREWALL_POLICY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateFirewallPolicyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetCreateFirewallPolicyOrStr](amazon_network_firewall/models/enums/x_amz_target_create_firewall_policy.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_network_firewall/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_network_firewall/core/results.py)&#91;None, [CreateFirewallPolicyErrorBody](amazon_network_firewall/errors/create_firewall_policy_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateFirewallPolicyErrorBody](amazon_network_firewall/errors/create_firewall_policy_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_network_firewall/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_network_firewall/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_rule_group(x_amz_target: XAmzTargetCreateRuleGroupOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateRuleGroupErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates the specified stateless or stateful rule group, which includes the rules for network traffic inspection, a capacity setting, and tags. You provide your rule group specification in your request using either RuleGroup or Rules.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_network_firewall.with_raw_response.create_rule_group(
    XAmzTargetCreateRuleGroup.NETWORK_FIREWALL_20201112_CREATE_RULE_GROUP
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateRuleGroupErrorBody
```

**Async**

```python
result = await async_client.aws_network_firewall.with_raw_response.create_rule_group(
    XAmzTargetCreateRuleGroup.NETWORK_FIREWALL_20201112_CREATE_RULE_GROUP
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateRuleGroupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetCreateRuleGroupOrStr](amazon_network_firewall/models/enums/x_amz_target_create_rule_group.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_network_firewall/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_network_firewall/core/results.py)&#91;None, [CreateRuleGroupErrorBody](amazon_network_firewall/errors/create_rule_group_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateRuleGroupErrorBody](amazon_network_firewall/errors/create_rule_group_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_network_firewall/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_network_firewall/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_tls_inspection_configuration(x_amz_target: XAmzTargetCreateTlsInspectionConfigurationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateTlsInspectionConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates an Network Firewall TLS inspection configuration. Network Firewall uses TLS inspection configurations to decrypt your firewall's inbound and outbound SSL/TLS traffic. After decryption, Network Firewall inspects the traffic according to your firewall policy's stateful rules, and then re-encrypts it before sending it to its destination. You can enable inspection of your firewall's inbound traffic, outbound traffic, or both. To use TLS inspection with your firewall, you must first import or provision certificates using ACM, create a TLS inspection configuration, add that configuration to a new firewall policy, and then associate that policy with your firewall. To update the settings for a TLS inspection configuration, use UpdateTLSInspectionConfiguration. To manage a TLS inspection configuration's tags, use the standard Amazon Web Services resource tagging operations, ListTagsForResource, TagResource, and UntagResource. To retrieve information about TLS inspection configurations, use ListTLSInspectionConfigurations and DescribeTLSInspectionConfiguration. For more information about TLS inspection configurations, see Inspecting SSL/TLS traffic with TLS inspection configurations

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_network_firewall.with_raw_response.create_tls_inspection_configuration(
    XAmzTargetCreateTlsInspectionConfiguration.NETWORK_FIREWALL_20201112_CREATE_TLS_INSPECTION_CONFIGURATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateTlsInspectionConfigurationErrorBody
```

**Async**

```python
result = await async_client.aws_network_firewall.with_raw_response.create_tls_inspection_configuration(
    XAmzTargetCreateTlsInspectionConfiguration.NETWORK_FIREWALL_20201112_CREATE_TLS_INSPECTION_CONFIGURATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateTlsInspectionConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetCreateTlsInspectionConfigurationOrStr](amazon_network_firewall/models/enums/x_amz_target_create_tls_inspection_configuration.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_network_firewall/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_network_firewall/core/results.py)&#91;None, [CreateTlsInspectionConfigurationErrorBody](amazon_network_firewall/errors/create_tls_inspection_configuration_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateTlsInspectionConfigurationErrorBody](amazon_network_firewall/errors/create_tls_inspection_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_network_firewall/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_network_firewall/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_firewall(x_amz_target: XAmzTargetDeleteFirewallOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteFirewallErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the specified Firewall and its FirewallStatus. This operation requires the firewall's DeleteProtection flag to be FALSE. You can't revert this operation. You can check whether a firewall is in use by reviewing the route tables for the Availability Zones where you have firewall subnet mappings. Retrieve the subnet mappings by calling DescribeFirewall. You define and update the route tables through Amazon VPC. As needed, update the route tables for the zones to remove the firewall endpoints. When the route tables no longer use the firewall endpoints, you can remove the firewall safely. To delete a firewall, remove the delete protection if you need to using UpdateFirewallDeleteProtection, then delete the firewall by calling DeleteFirewall.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_network_firewall.with_raw_response.delete_firewall(
    XAmzTargetDeleteFirewall.NETWORK_FIREWALL_20201112_DELETE_FIREWALL
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteFirewallErrorBody
```

**Async**

```python
result = await async_client.aws_network_firewall.with_raw_response.delete_firewall(
    XAmzTargetDeleteFirewall.NETWORK_FIREWALL_20201112_DELETE_FIREWALL
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteFirewallErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteFirewallOrStr](amazon_network_firewall/models/enums/x_amz_target_delete_firewall.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_network_firewall/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_network_firewall/core/results.py)&#91;None, [DeleteFirewallErrorBody](amazon_network_firewall/errors/delete_firewall_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteFirewallErrorBody](amazon_network_firewall/errors/delete_firewall_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_network_firewall/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_network_firewall/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_firewall_policy(x_amz_target: XAmzTargetDeleteFirewallPolicyOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteFirewallPolicyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the specified FirewallPolicy.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_network_firewall.with_raw_response.delete_firewall_policy(
    XAmzTargetDeleteFirewallPolicy.NETWORK_FIREWALL_20201112_DELETE_FIREWALL_POLICY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteFirewallPolicyErrorBody
```

**Async**

```python
result = await async_client.aws_network_firewall.with_raw_response.delete_firewall_policy(
    XAmzTargetDeleteFirewallPolicy.NETWORK_FIREWALL_20201112_DELETE_FIREWALL_POLICY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteFirewallPolicyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteFirewallPolicyOrStr](amazon_network_firewall/models/enums/x_amz_target_delete_firewall_policy.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_network_firewall/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_network_firewall/core/results.py)&#91;None, [DeleteFirewallPolicyErrorBody](amazon_network_firewall/errors/delete_firewall_policy_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteFirewallPolicyErrorBody](amazon_network_firewall/errors/delete_firewall_policy_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_network_firewall/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_network_firewall/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_resource_policy(x_amz_target: XAmzTargetDeleteResourcePolicyOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteResourcePolicyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a resource policy that you created in a PutResourcePolicy request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_network_firewall.with_raw_response.delete_resource_policy(
    XAmzTargetDeleteResourcePolicy.NETWORK_FIREWALL_20201112_DELETE_RESOURCE_POLICY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteResourcePolicyErrorBody
```

**Async**

```python
result = await async_client.aws_network_firewall.with_raw_response.delete_resource_policy(
    XAmzTargetDeleteResourcePolicy.NETWORK_FIREWALL_20201112_DELETE_RESOURCE_POLICY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteResourcePolicyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteResourcePolicyOrStr](amazon_network_firewall/models/enums/x_amz_target_delete_resource_policy.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_network_firewall/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_network_firewall/core/results.py)&#91;None, [DeleteResourcePolicyErrorBody](amazon_network_firewall/errors/delete_resource_policy_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteResourcePolicyErrorBody](amazon_network_firewall/errors/delete_resource_policy_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_network_firewall/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_network_firewall/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_rule_group(x_amz_target: XAmzTargetDeleteRuleGroupOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteRuleGroupErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the specified RuleGroup.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_network_firewall.with_raw_response.delete_rule_group(
    XAmzTargetDeleteRuleGroup.NETWORK_FIREWALL_20201112_DELETE_RULE_GROUP
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteRuleGroupErrorBody
```

**Async**

```python
result = await async_client.aws_network_firewall.with_raw_response.delete_rule_group(
    XAmzTargetDeleteRuleGroup.NETWORK_FIREWALL_20201112_DELETE_RULE_GROUP
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteRuleGroupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteRuleGroupOrStr](amazon_network_firewall/models/enums/x_amz_target_delete_rule_group.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_network_firewall/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_network_firewall/core/results.py)&#91;None, [DeleteRuleGroupErrorBody](amazon_network_firewall/errors/delete_rule_group_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteRuleGroupErrorBody](amazon_network_firewall/errors/delete_rule_group_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_network_firewall/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_network_firewall/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_tls_inspection_configuration(x_amz_target: XAmzTargetDeleteTlsInspectionConfigurationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteTlsInspectionConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the specified TLSInspectionConfiguration.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_network_firewall.with_raw_response.delete_tls_inspection_configuration(
    XAmzTargetDeleteTlsInspectionConfiguration.NETWORK_FIREWALL_20201112_DELETE_TLS_INSPECTION_CONFIGURATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteTlsInspectionConfigurationErrorBody
```

**Async**

```python
result = await async_client.aws_network_firewall.with_raw_response.delete_tls_inspection_configuration(
    XAmzTargetDeleteTlsInspectionConfiguration.NETWORK_FIREWALL_20201112_DELETE_TLS_INSPECTION_CONFIGURATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteTlsInspectionConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteTlsInspectionConfigurationOrStr](amazon_network_firewall/models/enums/x_amz_target_delete_tls_inspection_configuration.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_network_firewall/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_network_firewall/core/results.py)&#91;None, [DeleteTlsInspectionConfigurationErrorBody](amazon_network_firewall/errors/delete_tls_inspection_configuration_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteTlsInspectionConfigurationErrorBody](amazon_network_firewall/errors/delete_tls_inspection_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_network_firewall/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_network_firewall/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_firewall(x_amz_target: XAmzTargetDescribeFirewallOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeFirewallErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the data objects for the specified firewall.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_network_firewall.with_raw_response.describe_firewall(
    XAmzTargetDescribeFirewall.NETWORK_FIREWALL_20201112_DESCRIBE_FIREWALL
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeFirewallErrorBody
```

**Async**

```python
result = await async_client.aws_network_firewall.with_raw_response.describe_firewall(
    XAmzTargetDescribeFirewall.NETWORK_FIREWALL_20201112_DESCRIBE_FIREWALL
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeFirewallErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeFirewallOrStr](amazon_network_firewall/models/enums/x_amz_target_describe_firewall.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_network_firewall/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_network_firewall/core/results.py)&#91;None, [DescribeFirewallErrorBody](amazon_network_firewall/errors/describe_firewall_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeFirewallErrorBody](amazon_network_firewall/errors/describe_firewall_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_network_firewall/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_network_firewall/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_firewall_policy(x_amz_target: XAmzTargetDescribeFirewallPolicyOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeFirewallPolicyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the data objects for the specified firewall policy.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_network_firewall.with_raw_response.describe_firewall_policy(
    XAmzTargetDescribeFirewallPolicy.NETWORK_FIREWALL_20201112_DESCRIBE_FIREWALL_POLICY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeFirewallPolicyErrorBody
```

**Async**

```python
result = await async_client.aws_network_firewall.with_raw_response.describe_firewall_policy(
    XAmzTargetDescribeFirewallPolicy.NETWORK_FIREWALL_20201112_DESCRIBE_FIREWALL_POLICY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeFirewallPolicyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeFirewallPolicyOrStr](amazon_network_firewall/models/enums/x_amz_target_describe_firewall_policy.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_network_firewall/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_network_firewall/core/results.py)&#91;None, [DescribeFirewallPolicyErrorBody](amazon_network_firewall/errors/describe_firewall_policy_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeFirewallPolicyErrorBody](amazon_network_firewall/errors/describe_firewall_policy_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_network_firewall/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_network_firewall/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_logging_configuration(x_amz_target: XAmzTargetDescribeLoggingConfigurationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeLoggingConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the logging configuration for the specified firewall.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_network_firewall.with_raw_response.describe_logging_configuration(
    XAmzTargetDescribeLoggingConfiguration.NETWORK_FIREWALL_20201112_DESCRIBE_LOGGING_CONFIGURATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeLoggingConfigurationErrorBody
```

**Async**

```python
result = await async_client.aws_network_firewall.with_raw_response.describe_logging_configuration(
    XAmzTargetDescribeLoggingConfiguration.NETWORK_FIREWALL_20201112_DESCRIBE_LOGGING_CONFIGURATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeLoggingConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeLoggingConfigurationOrStr](amazon_network_firewall/models/enums/x_amz_target_describe_logging_configuration.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_network_firewall/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_network_firewall/core/results.py)&#91;None, [DescribeLoggingConfigurationErrorBody](amazon_network_firewall/errors/describe_logging_configuration_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeLoggingConfigurationErrorBody](amazon_network_firewall/errors/describe_logging_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_network_firewall/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_network_firewall/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_resource_policy(x_amz_target: XAmzTargetDescribeResourcePolicyOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeResourcePolicyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves a resource policy that you created in a PutResourcePolicy request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_network_firewall.with_raw_response.describe_resource_policy(
    XAmzTargetDescribeResourcePolicy.NETWORK_FIREWALL_20201112_DESCRIBE_RESOURCE_POLICY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeResourcePolicyErrorBody
```

**Async**

```python
result = await async_client.aws_network_firewall.with_raw_response.describe_resource_policy(
    XAmzTargetDescribeResourcePolicy.NETWORK_FIREWALL_20201112_DESCRIBE_RESOURCE_POLICY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeResourcePolicyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeResourcePolicyOrStr](amazon_network_firewall/models/enums/x_amz_target_describe_resource_policy.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_network_firewall/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_network_firewall/core/results.py)&#91;None, [DescribeResourcePolicyErrorBody](amazon_network_firewall/errors/describe_resource_policy_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeResourcePolicyErrorBody](amazon_network_firewall/errors/describe_resource_policy_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_network_firewall/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_network_firewall/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_rule_group(x_amz_target: XAmzTargetDescribeRuleGroupOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeRuleGroupErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the data objects for the specified rule group.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_network_firewall.with_raw_response.describe_rule_group(
    XAmzTargetDescribeRuleGroup.NETWORK_FIREWALL_20201112_DESCRIBE_RULE_GROUP
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeRuleGroupErrorBody
```

**Async**

```python
result = await async_client.aws_network_firewall.with_raw_response.describe_rule_group(
    XAmzTargetDescribeRuleGroup.NETWORK_FIREWALL_20201112_DESCRIBE_RULE_GROUP
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeRuleGroupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeRuleGroupOrStr](amazon_network_firewall/models/enums/x_amz_target_describe_rule_group.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_network_firewall/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_network_firewall/core/results.py)&#91;None, [DescribeRuleGroupErrorBody](amazon_network_firewall/errors/describe_rule_group_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeRuleGroupErrorBody](amazon_network_firewall/errors/describe_rule_group_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_network_firewall/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_network_firewall/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_rule_group_metadata(x_amz_target: XAmzTargetDescribeRuleGroupMetadataOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeRuleGroupMetadataErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

High-level information about a rule group, returned by operations like create and describe. You can use the information provided in the metadata to retrieve and manage a rule group. You can retrieve all objects for a rule group by calling DescribeRuleGroup.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_network_firewall.with_raw_response.describe_rule_group_metadata(
    XAmzTargetDescribeRuleGroupMetadata.NETWORK_FIREWALL_20201112_DESCRIBE_RULE_GROUP_METADATA
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeRuleGroupMetadataErrorBody
```

**Async**

```python
result = await async_client.aws_network_firewall.with_raw_response.describe_rule_group_metadata(
    XAmzTargetDescribeRuleGroupMetadata.NETWORK_FIREWALL_20201112_DESCRIBE_RULE_GROUP_METADATA
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeRuleGroupMetadataErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeRuleGroupMetadataOrStr](amazon_network_firewall/models/enums/x_amz_target_describe_rule_group_metadata.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_network_firewall/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_network_firewall/core/results.py)&#91;None, [DescribeRuleGroupMetadataErrorBody](amazon_network_firewall/errors/describe_rule_group_metadata_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeRuleGroupMetadataErrorBody](amazon_network_firewall/errors/describe_rule_group_metadata_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_network_firewall/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_network_firewall/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_tls_inspection_configuration(x_amz_target: XAmzTargetDescribeTlsInspectionConfigurationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeTlsInspectionConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the data objects for the specified TLS inspection configuration.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_network_firewall.with_raw_response.describe_tls_inspection_configuration(
    XAmzTargetDescribeTlsInspectionConfiguration.NETWORK_FIREWALL_20201112_DESCRIBE_TLS_INSPECTION_CONFIGURATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeTlsInspectionConfigurationErrorBody
```

**Async**

```python
result = await async_client.aws_network_firewall.with_raw_response.describe_tls_inspection_configuration(
    XAmzTargetDescribeTlsInspectionConfiguration.NETWORK_FIREWALL_20201112_DESCRIBE_TLS_INSPECTION_CONFIGURATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeTlsInspectionConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeTlsInspectionConfigurationOrStr](amazon_network_firewall/models/enums/x_amz_target_describe_tls_inspection_configuration.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_network_firewall/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_network_firewall/core/results.py)&#91;None, [DescribeTlsInspectionConfigurationErrorBody](amazon_network_firewall/errors/describe_tls_inspection_configuration_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeTlsInspectionConfigurationErrorBody](amazon_network_firewall/errors/describe_tls_inspection_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_network_firewall/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_network_firewall/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def disassociate_subnets(x_amz_target: XAmzTargetDisassociateSubnetsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DisassociateSubnetsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Removes the specified subnet associations from the firewall. This removes the firewall endpoints from the subnets and removes any network filtering protections that the endpoints were providing.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_network_firewall.with_raw_response.disassociate_subnets(
    XAmzTargetDisassociateSubnets.NETWORK_FIREWALL_20201112_DISASSOCIATE_SUBNETS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DisassociateSubnetsErrorBody
```

**Async**

```python
result = await async_client.aws_network_firewall.with_raw_response.disassociate_subnets(
    XAmzTargetDisassociateSubnets.NETWORK_FIREWALL_20201112_DISASSOCIATE_SUBNETS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DisassociateSubnetsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDisassociateSubnetsOrStr](amazon_network_firewall/models/enums/x_amz_target_disassociate_subnets.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_network_firewall/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_network_firewall/core/results.py)&#91;None, [DisassociateSubnetsErrorBody](amazon_network_firewall/errors/disassociate_subnets_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DisassociateSubnetsErrorBody](amazon_network_firewall/errors/disassociate_subnets_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_network_firewall/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_network_firewall/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_firewall_policies(x_amz_target: XAmzTargetListFirewallPoliciesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListFirewallPoliciesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves the metadata for the firewall policies that you have defined. Depending on your setting for max results and the number of firewall policies, a single call might not return the full list.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_network_firewall.with_raw_response.list_firewall_policies(
    XAmzTargetListFirewallPolicies.NETWORK_FIREWALL_20201112_LIST_FIREWALL_POLICIES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListFirewallPoliciesErrorBody
```

**Async**

```python
result = await async_client.aws_network_firewall.with_raw_response.list_firewall_policies(
    XAmzTargetListFirewallPolicies.NETWORK_FIREWALL_20201112_LIST_FIREWALL_POLICIES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListFirewallPoliciesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListFirewallPoliciesOrStr](amazon_network_firewall/models/enums/x_amz_target_list_firewall_policies.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_network_firewall/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_network_firewall/core/results.py)&#91;None, [ListFirewallPoliciesErrorBody](amazon_network_firewall/errors/list_firewall_policies_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListFirewallPoliciesErrorBody](amazon_network_firewall/errors/list_firewall_policies_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_network_firewall/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_network_firewall/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_firewalls(x_amz_target: XAmzTargetListFirewallsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListFirewallsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves the metadata for the firewalls that you have defined. If you provide VPC identifiers in your request, this returns only the firewalls for those VPCs. Depending on your setting for max results and the number of firewalls, a single call might not return the full list.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_network_firewall.with_raw_response.list_firewalls(
    XAmzTargetListFirewalls.NETWORK_FIREWALL_20201112_LIST_FIREWALLS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListFirewallsErrorBody
```

**Async**

```python
result = await async_client.aws_network_firewall.with_raw_response.list_firewalls(
    XAmzTargetListFirewalls.NETWORK_FIREWALL_20201112_LIST_FIREWALLS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListFirewallsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListFirewallsOrStr](amazon_network_firewall/models/enums/x_amz_target_list_firewalls.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_network_firewall/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_network_firewall/core/results.py)&#91;None, [ListFirewallsErrorBody](amazon_network_firewall/errors/list_firewalls_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListFirewallsErrorBody](amazon_network_firewall/errors/list_firewalls_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_network_firewall/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_network_firewall/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_rule_groups(x_amz_target: XAmzTargetListRuleGroupsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListRuleGroupsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves the metadata for the rule groups that you have defined. Depending on your setting for max results and the number of rule groups, a single call might not return the full list.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_network_firewall.with_raw_response.list_rule_groups(
    XAmzTargetListRuleGroups.NETWORK_FIREWALL_20201112_LIST_RULE_GROUPS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListRuleGroupsErrorBody
```

**Async**

```python
result = await async_client.aws_network_firewall.with_raw_response.list_rule_groups(
    XAmzTargetListRuleGroups.NETWORK_FIREWALL_20201112_LIST_RULE_GROUPS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListRuleGroupsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListRuleGroupsOrStr](amazon_network_firewall/models/enums/x_amz_target_list_rule_groups.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_network_firewall/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_network_firewall/core/results.py)&#91;None, [ListRuleGroupsErrorBody](amazon_network_firewall/errors/list_rule_groups_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListRuleGroupsErrorBody](amazon_network_firewall/errors/list_rule_groups_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_network_firewall/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_network_firewall/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_tls_inspection_configurations(x_amz_target: XAmzTargetListTlsInspectionConfigurationsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListTlsInspectionConfigurationsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves the metadata for the TLS inspection configurations that you have defined. Depending on your setting for max results and the number of TLS inspection configurations, a single call might not return the full list.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_network_firewall.with_raw_response.list_tls_inspection_configurations(
    XAmzTargetListTlsInspectionConfigurations.NETWORK_FIREWALL_20201112_LIST_TLS_INSPECTION_CONFIGURATIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTlsInspectionConfigurationsErrorBody
```

**Async**

```python
result = await async_client.aws_network_firewall.with_raw_response.list_tls_inspection_configurations(
    XAmzTargetListTlsInspectionConfigurations.NETWORK_FIREWALL_20201112_LIST_TLS_INSPECTION_CONFIGURATIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTlsInspectionConfigurationsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListTlsInspectionConfigurationsOrStr](amazon_network_firewall/models/enums/x_amz_target_list_tls_inspection_configurations.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_network_firewall/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_network_firewall/core/results.py)&#91;None, [ListTlsInspectionConfigurationsErrorBody](amazon_network_firewall/errors/list_tls_inspection_configurations_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListTlsInspectionConfigurationsErrorBody](amazon_network_firewall/errors/list_tls_inspection_configurations_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_network_firewall/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_network_firewall/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_tags_for_resource(x_amz_target: XAmzTargetListTagsForResourceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListTagsForResourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves the tags associated with the specified resource. Tags are key:value pairs that you can use to categorize and manage your resources, for purposes like billing. For example, you might set the tag key to "customer" and the value to the customer name or ID. You can specify one or more tags to add to each Amazon Web Services resource, up to 50 tags for a resource. You can tag the Amazon Web Services resources that you manage through Network Firewall: firewalls, firewall policies, and rule groups.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_network_firewall.with_raw_response.list_tags_for_resource(
    XAmzTargetListTagsForResource.NETWORK_FIREWALL_20201112_LIST_TAGS_FOR_RESOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTagsForResourceErrorBody
```

**Async**

```python
result = await async_client.aws_network_firewall.with_raw_response.list_tags_for_resource(
    XAmzTargetListTagsForResource.NETWORK_FIREWALL_20201112_LIST_TAGS_FOR_RESOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTagsForResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListTagsForResourceOrStr](amazon_network_firewall/models/enums/x_amz_target_list_tags_for_resource.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_network_firewall/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_network_firewall/core/results.py)&#91;None, [ListTagsForResourceErrorBody](amazon_network_firewall/errors/list_tags_for_resource_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListTagsForResourceErrorBody](amazon_network_firewall/errors/list_tags_for_resource_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_network_firewall/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_network_firewall/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_resource_policy(x_amz_target: XAmzTargetPutResourcePolicyOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, PutResourcePolicyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates or updates an IAM policy for your rule group, firewall policy, or firewall. Use this to share these resources between accounts. This operation works in conjunction with the Amazon Web Services Resource Access Manager (RAM) service to manage resource sharing for Network Firewall. For information about using sharing with Network Firewall resources, see Sharing Network Firewall resources in the Network Firewall Developer Guide. Use this operation to create or update a resource policy for your Network Firewall rule group, firewall policy, or firewall. In the resource policy, you specify the accounts that you want to share the Network Firewall resource with and the operations that you want the accounts to be able to perform. When you add an account in the resource policy, you then run the following Resource Access Manager (RAM) operations to access and accept the shared resource. GetResourceShareInvitations - Returns the Amazon Resource Names (ARNs) of the resource share invitations. AcceptResourceShareInvitation - Accepts the share invitation for a specified resource share. For additional information about resource sharing using RAM, see Resource Access Manager User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_network_firewall.with_raw_response.put_resource_policy(
    XAmzTargetPutResourcePolicy.NETWORK_FIREWALL_20201112_PUT_RESOURCE_POLICY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutResourcePolicyErrorBody
```

**Async**

```python
result = await async_client.aws_network_firewall.with_raw_response.put_resource_policy(
    XAmzTargetPutResourcePolicy.NETWORK_FIREWALL_20201112_PUT_RESOURCE_POLICY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutResourcePolicyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetPutResourcePolicyOrStr](amazon_network_firewall/models/enums/x_amz_target_put_resource_policy.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_network_firewall/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_network_firewall/core/results.py)&#91;None, [PutResourcePolicyErrorBody](amazon_network_firewall/errors/put_resource_policy_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[PutResourcePolicyErrorBody](amazon_network_firewall/errors/put_resource_policy_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_network_firewall/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_network_firewall/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def tag_resource(x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, TagResourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Adds the specified tags to the specified resource. Tags are key:value pairs that you can use to categorize and manage your resources, for purposes like billing. For example, you might set the tag key to "customer" and the value to the customer name or ID. You can specify one or more tags to add to each Amazon Web Services resource, up to 50 tags for a resource. You can tag the Amazon Web Services resources that you manage through Network Firewall: firewalls, firewall policies, and rule groups.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_network_firewall.with_raw_response.tag_resource(
    XAmzTargetTagResource.NETWORK_FIREWALL_20201112_TAG_RESOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TagResourceErrorBody
```

**Async**

```python
result = await async_client.aws_network_firewall.with_raw_response.tag_resource(
    XAmzTargetTagResource.NETWORK_FIREWALL_20201112_TAG_RESOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TagResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetTagResourceOrStr](amazon_network_firewall/models/enums/x_amz_target_tag_resource.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_network_firewall/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_network_firewall/core/results.py)&#91;None, [TagResourceErrorBody](amazon_network_firewall/errors/tag_resource_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[TagResourceErrorBody](amazon_network_firewall/errors/tag_resource_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_network_firewall/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_network_firewall/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def untag_resource(x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UntagResourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Removes the tags with the specified keys from the specified resource. Tags are key:value pairs that you can use to categorize and manage your resources, for purposes like billing. For example, you might set the tag key to "customer" and the value to the customer name or ID. You can specify one or more tags to add to each Amazon Web Services resource, up to 50 tags for a resource. You can manage tags for the Amazon Web Services resources that you manage through Network Firewall: firewalls, firewall policies, and rule groups.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_network_firewall.with_raw_response.untag_resource(
    XAmzTargetUntagResource.NETWORK_FIREWALL_20201112_UNTAG_RESOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UntagResourceErrorBody
```

**Async**

```python
result = await async_client.aws_network_firewall.with_raw_response.untag_resource(
    XAmzTargetUntagResource.NETWORK_FIREWALL_20201112_UNTAG_RESOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UntagResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUntagResourceOrStr](amazon_network_firewall/models/enums/x_amz_target_untag_resource.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_network_firewall/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_network_firewall/core/results.py)&#91;None, [UntagResourceErrorBody](amazon_network_firewall/errors/untag_resource_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UntagResourceErrorBody](amazon_network_firewall/errors/untag_resource_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_network_firewall/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_network_firewall/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_firewall_delete_protection(x_amz_target: XAmzTargetUpdateFirewallDeleteProtectionOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateFirewallDeleteProtectionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Modifies the flag, DeleteProtection, which indicates whether it is possible to delete the firewall. If the flag is set to TRUE, the firewall is protected against deletion. This setting helps protect against accidentally deleting a firewall that's in use.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_network_firewall.with_raw_response.update_firewall_delete_protection(
    XAmzTargetUpdateFirewallDeleteProtection.NETWORK_FIREWALL_20201112_UPDATE_FIREWALL_DELETE_PROTECTION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateFirewallDeleteProtectionErrorBody
```

**Async**

```python
result = await async_client.aws_network_firewall.with_raw_response.update_firewall_delete_protection(
    XAmzTargetUpdateFirewallDeleteProtection.NETWORK_FIREWALL_20201112_UPDATE_FIREWALL_DELETE_PROTECTION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateFirewallDeleteProtectionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateFirewallDeleteProtectionOrStr](amazon_network_firewall/models/enums/x_amz_target_update_firewall_delete_protection.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_network_firewall/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_network_firewall/core/results.py)&#91;None, [UpdateFirewallDeleteProtectionErrorBody](amazon_network_firewall/errors/update_firewall_delete_protection_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateFirewallDeleteProtectionErrorBody](amazon_network_firewall/errors/update_firewall_delete_protection_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_network_firewall/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_network_firewall/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_firewall_description(x_amz_target: XAmzTargetUpdateFirewallDescriptionOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateFirewallDescriptionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Modifies the description for the specified firewall. Use the description to help you identify the firewall when you're working with it.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_network_firewall.with_raw_response.update_firewall_description(
    XAmzTargetUpdateFirewallDescription.NETWORK_FIREWALL_20201112_UPDATE_FIREWALL_DESCRIPTION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateFirewallDescriptionErrorBody
```

**Async**

```python
result = await async_client.aws_network_firewall.with_raw_response.update_firewall_description(
    XAmzTargetUpdateFirewallDescription.NETWORK_FIREWALL_20201112_UPDATE_FIREWALL_DESCRIPTION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateFirewallDescriptionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateFirewallDescriptionOrStr](amazon_network_firewall/models/enums/x_amz_target_update_firewall_description.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_network_firewall/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_network_firewall/core/results.py)&#91;None, [UpdateFirewallDescriptionErrorBody](amazon_network_firewall/errors/update_firewall_description_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateFirewallDescriptionErrorBody](amazon_network_firewall/errors/update_firewall_description_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_network_firewall/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_network_firewall/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_firewall_encryption_configuration(x_amz_target: XAmzTargetUpdateFirewallEncryptionConfigurationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateFirewallEncryptionConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

A complex type that contains settings for encryption of your firewall resources.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_network_firewall.with_raw_response.update_firewall_encryption_configuration(
    XAmzTargetUpdateFirewallEncryptionConfiguration.NETWORK_FIREWALL_20201112_UPDATE_FIREWALL_ENCRYPTION_CONFIGURATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateFirewallEncryptionConfigurationErrorBody
```

**Async**

```python
result = await async_client.aws_network_firewall.with_raw_response.update_firewall_encryption_configuration(
    XAmzTargetUpdateFirewallEncryptionConfiguration.NETWORK_FIREWALL_20201112_UPDATE_FIREWALL_ENCRYPTION_CONFIGURATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateFirewallEncryptionConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateFirewallEncryptionConfigurationOrStr](amazon_network_firewall/models/enums/x_amz_target_update_firewall_encryption_configuration.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_network_firewall/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_network_firewall/core/results.py)&#91;None, [UpdateFirewallEncryptionConfigurationErrorBody](amazon_network_firewall/errors/update_firewall_encryption_configuration_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateFirewallEncryptionConfigurationErrorBody](amazon_network_firewall/errors/update_firewall_encryption_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_network_firewall/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_network_firewall/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_firewall_policy(x_amz_target: XAmzTargetUpdateFirewallPolicyOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateFirewallPolicyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the properties of the specified firewall policy.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_network_firewall.with_raw_response.update_firewall_policy(
    XAmzTargetUpdateFirewallPolicy.NETWORK_FIREWALL_20201112_UPDATE_FIREWALL_POLICY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateFirewallPolicyErrorBody
```

**Async**

```python
result = await async_client.aws_network_firewall.with_raw_response.update_firewall_policy(
    XAmzTargetUpdateFirewallPolicy.NETWORK_FIREWALL_20201112_UPDATE_FIREWALL_POLICY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateFirewallPolicyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateFirewallPolicyOrStr](amazon_network_firewall/models/enums/x_amz_target_update_firewall_policy.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_network_firewall/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_network_firewall/core/results.py)&#91;None, [UpdateFirewallPolicyErrorBody](amazon_network_firewall/errors/update_firewall_policy_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateFirewallPolicyErrorBody](amazon_network_firewall/errors/update_firewall_policy_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_network_firewall/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_network_firewall/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_firewall_policy_change_protection(x_amz_target: XAmzTargetUpdateFirewallPolicyChangeProtectionOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateFirewallPolicyChangeProtectionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Modifies the flag, ChangeProtection, which indicates whether it is possible to change the firewall. If the flag is set to TRUE, the firewall is protected from changes. This setting helps protect against accidentally changing a firewall that's in use.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_network_firewall.with_raw_response.update_firewall_policy_change_protection(
    XAmzTargetUpdateFirewallPolicyChangeProtection.NETWORK_FIREWALL_20201112_UPDATE_FIREWALL_POLICY_CHANGE_PROTECTION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateFirewallPolicyChangeProtectionErrorBody
```

**Async**

```python
result = await async_client.aws_network_firewall.with_raw_response.update_firewall_policy_change_protection(
    XAmzTargetUpdateFirewallPolicyChangeProtection.NETWORK_FIREWALL_20201112_UPDATE_FIREWALL_POLICY_CHANGE_PROTECTION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateFirewallPolicyChangeProtectionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateFirewallPolicyChangeProtectionOrStr](amazon_network_firewall/models/enums/x_amz_target_update_firewall_policy_change_protection.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_network_firewall/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_network_firewall/core/results.py)&#91;None, [UpdateFirewallPolicyChangeProtectionErrorBody](amazon_network_firewall/errors/update_firewall_policy_change_protection_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateFirewallPolicyChangeProtectionErrorBody](amazon_network_firewall/errors/update_firewall_policy_change_protection_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_network_firewall/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_network_firewall/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_logging_configuration(x_amz_target: XAmzTargetUpdateLoggingConfigurationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateLoggingConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Sets the logging configuration for the specified firewall. To change the logging configuration, retrieve the LoggingConfiguration by calling DescribeLoggingConfiguration, then change it and provide the modified object to this update call. You must change the logging configuration one LogDestinationConfig at a time inside the retrieved LoggingConfiguration object. You can perform only one of the following actions in any call to UpdateLoggingConfiguration: Create a new log destination object by adding a single LogDestinationConfig array element to LogDestinationConfigs. Delete a log destination object by removing a single LogDestinationConfig array element from LogDestinationConfigs. Change the LogDestination setting in a single LogDestinationConfig array element. You can't change the LogDestinationType or LogType in a LogDestinationConfig. To change these settings, delete the existing LogDestinationConfig object and create a new one, using two separate calls to this update operation.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_network_firewall.with_raw_response.update_logging_configuration(
    XAmzTargetUpdateLoggingConfiguration.NETWORK_FIREWALL_20201112_UPDATE_LOGGING_CONFIGURATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateLoggingConfigurationErrorBody
```

**Async**

```python
result = await async_client.aws_network_firewall.with_raw_response.update_logging_configuration(
    XAmzTargetUpdateLoggingConfiguration.NETWORK_FIREWALL_20201112_UPDATE_LOGGING_CONFIGURATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateLoggingConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateLoggingConfigurationOrStr](amazon_network_firewall/models/enums/x_amz_target_update_logging_configuration.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_network_firewall/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_network_firewall/core/results.py)&#91;None, [UpdateLoggingConfigurationErrorBody](amazon_network_firewall/errors/update_logging_configuration_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateLoggingConfigurationErrorBody](amazon_network_firewall/errors/update_logging_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_network_firewall/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_network_firewall/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_rule_group(x_amz_target: XAmzTargetUpdateRuleGroupOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateRuleGroupErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the rule settings for the specified rule group. You use a rule group by reference in one or more firewall policies. When you modify a rule group, you modify all firewall policies that use the rule group. To update a rule group, first call DescribeRuleGroup to retrieve the current RuleGroup object, update the object as needed, and then provide the updated object to this call.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_network_firewall.with_raw_response.update_rule_group(
    XAmzTargetUpdateRuleGroup.NETWORK_FIREWALL_20201112_UPDATE_RULE_GROUP
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateRuleGroupErrorBody
```

**Async**

```python
result = await async_client.aws_network_firewall.with_raw_response.update_rule_group(
    XAmzTargetUpdateRuleGroup.NETWORK_FIREWALL_20201112_UPDATE_RULE_GROUP
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateRuleGroupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateRuleGroupOrStr](amazon_network_firewall/models/enums/x_amz_target_update_rule_group.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_network_firewall/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_network_firewall/core/results.py)&#91;None, [UpdateRuleGroupErrorBody](amazon_network_firewall/errors/update_rule_group_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateRuleGroupErrorBody](amazon_network_firewall/errors/update_rule_group_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_network_firewall/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_network_firewall/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_subnet_change_protection(x_amz_target: XAmzTargetUpdateSubnetChangeProtectionOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateSubnetChangeProtectionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `POST` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_network_firewall.with_raw_response.update_subnet_change_protection(
    XAmzTargetUpdateSubnetChangeProtection.NETWORK_FIREWALL_20201112_UPDATE_SUBNET_CHANGE_PROTECTION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateSubnetChangeProtectionErrorBody
```

**Async**

```python
result = await async_client.aws_network_firewall.with_raw_response.update_subnet_change_protection(
    XAmzTargetUpdateSubnetChangeProtection.NETWORK_FIREWALL_20201112_UPDATE_SUBNET_CHANGE_PROTECTION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateSubnetChangeProtectionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateSubnetChangeProtectionOrStr](amazon_network_firewall/models/enums/x_amz_target_update_subnet_change_protection.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_network_firewall/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_network_firewall/core/results.py)&#91;None, [UpdateSubnetChangeProtectionErrorBody](amazon_network_firewall/errors/update_subnet_change_protection_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateSubnetChangeProtectionErrorBody](amazon_network_firewall/errors/update_subnet_change_protection_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_network_firewall/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_network_firewall/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_tls_inspection_configuration(x_amz_target: XAmzTargetUpdateTlsInspectionConfigurationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateTlsInspectionConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the TLS inspection configuration settings for the specified TLS inspection configuration. You use a TLS inspection configuration by referencing it in one or more firewall policies. When you modify a TLS inspection configuration, you modify all firewall policies that use the TLS inspection configuration. To update a TLS inspection configuration, first call DescribeTLSInspectionConfiguration to retrieve the current TLSInspectionConfiguration object, update the object as needed, and then provide the updated object to this call.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_network_firewall.with_raw_response.update_tls_inspection_configuration(
    XAmzTargetUpdateTlsInspectionConfiguration.NETWORK_FIREWALL_20201112_UPDATE_TLS_INSPECTION_CONFIGURATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateTlsInspectionConfigurationErrorBody
```

**Async**

```python
result = await async_client.aws_network_firewall.with_raw_response.update_tls_inspection_configuration(
    XAmzTargetUpdateTlsInspectionConfiguration.NETWORK_FIREWALL_20201112_UPDATE_TLS_INSPECTION_CONFIGURATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateTlsInspectionConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateTlsInspectionConfigurationOrStr](amazon_network_firewall/models/enums/x_amz_target_update_tls_inspection_configuration.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_network_firewall/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_network_firewall/core/results.py)&#91;None, [UpdateTlsInspectionConfigurationErrorBody](amazon_network_firewall/errors/update_tls_inspection_configuration_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateTlsInspectionConfigurationErrorBody](amazon_network_firewall/errors/update_tls_inspection_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_network_firewall/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_network_firewall/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## ContainerAssociation

> Source: [ContainerAssociation](amazon_network_firewall/apis/container_association.py)

<details>
<summary><code>def create_container_association(x_amz_target: XAmzTargetAwsNetworkFirewallContainerAssociationApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateContainerAssociationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a Network Firewall container association. The association monitors container lifecycle events in your Amazon ECS or Amazon EKS clusters and resolves running container addresses for use in firewall rules.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.container_association.with_raw_response.create_container_association(
    XAmzTargetAwsNetworkFirewallContainerAssociationApi.NETWORK_FIREWALL_20201112_CREATE_CONTAINER_ASSOCIATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateContainerAssociationErrorBody
```

**Async**

```python
result = await async_client.container_association.with_raw_response.create_container_association(
    XAmzTargetAwsNetworkFirewallContainerAssociationApi.NETWORK_FIREWALL_20201112_CREATE_CONTAINER_ASSOCIATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateContainerAssociationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAwsNetworkFirewallContainerAssociationApiOrStr](amazon_network_firewall/models/enums/x_amz_target_aws_network_firewall_container_association_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_network_firewall/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_network_firewall/core/results.py)&#91;None, [CreateContainerAssociationErrorBody](amazon_network_firewall/errors/create_container_association_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateContainerAssociationErrorBody](amazon_network_firewall/errors/create_container_association_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_network_firewall/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_network_firewall/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_container_association(x_amz_target: XAmzTargetDeleteContainerAssociationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteContainerAssociationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a container association. The resource transitions to a DELETING state. Deletion is asynchronous - Network Firewall returns immediately while cleanup proceeds in the background. You can't delete a container association while a rule group references it.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.container_association.with_raw_response.delete_container_association(
    XAmzTargetDeleteContainerAssociation.NETWORK_FIREWALL_20201112_DELETE_CONTAINER_ASSOCIATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteContainerAssociationErrorBody
```

**Async**

```python
result = await async_client.container_association.with_raw_response.delete_container_association(
    XAmzTargetDeleteContainerAssociation.NETWORK_FIREWALL_20201112_DELETE_CONTAINER_ASSOCIATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteContainerAssociationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteContainerAssociationOrStr](amazon_network_firewall/models/enums/x_amz_target_delete_container_association.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_network_firewall/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_network_firewall/core/results.py)&#91;None, [DeleteContainerAssociationErrorBody](amazon_network_firewall/errors/delete_container_association_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteContainerAssociationErrorBody](amazon_network_firewall/errors/delete_container_association_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_network_firewall/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_network_firewall/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_container_association(x_amz_target: XAmzTargetDescribeContainerAssociationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeContainerAssociationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves the configuration and status of a container association.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.container_association.with_raw_response.describe_container_association(
    XAmzTargetDescribeContainerAssociation.NETWORK_FIREWALL_20201112_DESCRIBE_CONTAINER_ASSOCIATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeContainerAssociationErrorBody
```

**Async**

```python
result = await async_client.container_association.with_raw_response.describe_container_association(
    XAmzTargetDescribeContainerAssociation.NETWORK_FIREWALL_20201112_DESCRIBE_CONTAINER_ASSOCIATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeContainerAssociationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeContainerAssociationOrStr](amazon_network_firewall/models/enums/x_amz_target_describe_container_association.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_network_firewall/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_network_firewall/core/results.py)&#91;None, [DescribeContainerAssociationErrorBody](amazon_network_firewall/errors/describe_container_association_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeContainerAssociationErrorBody](amazon_network_firewall/errors/describe_container_association_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_network_firewall/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_network_firewall/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_container_associations(x_amz_target: XAmzTargetListContainerAssociationsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListContainerAssociationsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the container associations in your account and Region. Use the NextToken parameter in subsequent requests to retrieve additional results.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.container_association.with_raw_response.list_container_associations(
    XAmzTargetListContainerAssociations.NETWORK_FIREWALL_20201112_LIST_CONTAINER_ASSOCIATIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListContainerAssociationsErrorBody
```

**Async**

```python
result = await async_client.container_association.with_raw_response.list_container_associations(
    XAmzTargetListContainerAssociations.NETWORK_FIREWALL_20201112_LIST_CONTAINER_ASSOCIATIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListContainerAssociationsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListContainerAssociationsOrStr](amazon_network_firewall/models/enums/x_amz_target_list_container_associations.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_network_firewall/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_network_firewall/core/results.py)&#91;None, [ListContainerAssociationsErrorBody](amazon_network_firewall/errors/list_container_associations_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListContainerAssociationsErrorBody](amazon_network_firewall/errors/list_container_associations_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_network_firewall/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_network_firewall/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_container_association(x_amz_target: XAmzTargetUpdateContainerAssociationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateContainerAssociationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the monitoring configurations and description of a container association. You can't change the container type after creation. Provide an update token to enable optimistic concurrency control.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.container_association.with_raw_response.update_container_association(
    XAmzTargetUpdateContainerAssociation.NETWORK_FIREWALL_20201112_UPDATE_CONTAINER_ASSOCIATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateContainerAssociationErrorBody
```

**Async**

```python
result = await async_client.container_association.with_raw_response.update_container_association(
    XAmzTargetUpdateContainerAssociation.NETWORK_FIREWALL_20201112_UPDATE_CONTAINER_ASSOCIATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateContainerAssociationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateContainerAssociationOrStr](amazon_network_firewall/models/enums/x_amz_target_update_container_association.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_network_firewall/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_network_firewall/core/results.py)&#91;None, [UpdateContainerAssociationErrorBody](amazon_network_firewall/errors/update_container_association_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateContainerAssociationErrorBody](amazon_network_firewall/errors/update_container_association_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_network_firewall/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_network_firewall/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## FirewallPolicyV2Api

> Source: [FirewallPolicyV2Api](amazon_network_firewall/apis/firewall_policy_v2_api.py)

<details>
<summary><code>def create_firewall_policy_v2(x_amz_target: XAmzTargetAwsNetworkFirewallFirewallPolicyV2ApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateFirewallPolicyV2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a Next Generation policy according to the specifications. A Next Generation policy defines the behavior of a firewall in a collection of firewall engine and IPS engine rule groups and other settings. You can use one firewall policy for multiple firewalls. For more information, see Next Generation policies in the Network Firewall Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.firewall_policy_v2_api.with_raw_response.create_firewall_policy_v2(
    XAmzTargetAwsNetworkFirewallFirewallPolicyV2Api.NETWORK_FIREWALL_20201112_CREATE_FIREWALL_POLICY_V2
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateFirewallPolicyV2ErrorBody
```

**Async**

```python
result = await async_client.firewall_policy_v2_api.with_raw_response.create_firewall_policy_v2(
    XAmzTargetAwsNetworkFirewallFirewallPolicyV2Api.NETWORK_FIREWALL_20201112_CREATE_FIREWALL_POLICY_V2
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateFirewallPolicyV2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAwsNetworkFirewallFirewallPolicyV2ApiOrStr](amazon_network_firewall/models/enums/x_amz_target_aws_network_firewall_firewall_policy_v2_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_network_firewall/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_network_firewall/core/results.py)&#91;None, [CreateFirewallPolicyV2ErrorBody](amazon_network_firewall/errors/create_firewall_policy_v2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateFirewallPolicyV2ErrorBody](amazon_network_firewall/errors/create_firewall_policy_v2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_network_firewall/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_network_firewall/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_firewall_policy_v2(x_amz_target: XAmzTargetDeleteFirewallPolicyV2OrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteFirewallPolicyV2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the specified FirewallPolicyV2.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.firewall_policy_v2_api.with_raw_response.delete_firewall_policy_v2(
    XAmzTargetDeleteFirewallPolicyV2.NETWORK_FIREWALL_20201112_DELETE_FIREWALL_POLICY_V2
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteFirewallPolicyV2ErrorBody
```

**Async**

```python
result = await async_client.firewall_policy_v2_api.with_raw_response.delete_firewall_policy_v2(
    XAmzTargetDeleteFirewallPolicyV2.NETWORK_FIREWALL_20201112_DELETE_FIREWALL_POLICY_V2
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteFirewallPolicyV2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteFirewallPolicyV2OrStr](amazon_network_firewall/models/enums/x_amz_target_delete_firewall_policy_v2.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_network_firewall/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_network_firewall/core/results.py)&#91;None, [DeleteFirewallPolicyV2ErrorBody](amazon_network_firewall/errors/delete_firewall_policy_v2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteFirewallPolicyV2ErrorBody](amazon_network_firewall/errors/delete_firewall_policy_v2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_network_firewall/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_network_firewall/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_firewall_policy_v2(x_amz_target: XAmzTargetDescribeFirewallPolicyV2OrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeFirewallPolicyV2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the data objects for the specified Next Generation policy.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.firewall_policy_v2_api.with_raw_response.describe_firewall_policy_v2(
    XAmzTargetDescribeFirewallPolicyV2.NETWORK_FIREWALL_20201112_DESCRIBE_FIREWALL_POLICY_V2
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeFirewallPolicyV2ErrorBody
```

**Async**

```python
result = await async_client.firewall_policy_v2_api.with_raw_response.describe_firewall_policy_v2(
    XAmzTargetDescribeFirewallPolicyV2.NETWORK_FIREWALL_20201112_DESCRIBE_FIREWALL_POLICY_V2
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeFirewallPolicyV2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeFirewallPolicyV2OrStr](amazon_network_firewall/models/enums/x_amz_target_describe_firewall_policy_v2.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_network_firewall/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_network_firewall/core/results.py)&#91;None, [DescribeFirewallPolicyV2ErrorBody](amazon_network_firewall/errors/describe_firewall_policy_v2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeFirewallPolicyV2ErrorBody](amazon_network_firewall/errors/describe_firewall_policy_v2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_network_firewall/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_network_firewall/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_firewall_policy_v2(x_amz_target: XAmzTargetUpdateFirewallPolicyV2OrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateFirewallPolicyV2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the properties of the specified Next Generation policy.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.firewall_policy_v2_api.with_raw_response.update_firewall_policy_v2(
    XAmzTargetUpdateFirewallPolicyV2.NETWORK_FIREWALL_20201112_UPDATE_FIREWALL_POLICY_V2
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateFirewallPolicyV2ErrorBody
```

**Async**

```python
result = await async_client.firewall_policy_v2_api.with_raw_response.update_firewall_policy_v2(
    XAmzTargetUpdateFirewallPolicyV2.NETWORK_FIREWALL_20201112_UPDATE_FIREWALL_POLICY_V2
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateFirewallPolicyV2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateFirewallPolicyV2OrStr](amazon_network_firewall/models/enums/x_amz_target_update_firewall_policy_v2.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_network_firewall/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_network_firewall/core/results.py)&#91;None, [UpdateFirewallPolicyV2ErrorBody](amazon_network_firewall/errors/update_firewall_policy_v2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateFirewallPolicyV2ErrorBody](amazon_network_firewall/errors/update_firewall_policy_v2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_network_firewall/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_network_firewall/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## NetworkFirewallTransitGatewayAttachment

> Source: [NetworkFirewallTransitGatewayAttachment](amazon_network_firewall/apis/network_firewall_transit_gateway_attachment.py)

<details>
<summary><code>def accept_network_firewall_transit_gateway_attachment(x_amz_target: XAmzTargetAwsNetworkFirewallNetworkFirewallTransitGatewayAttachmentApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, AcceptNetworkFirewallTransitGatewayAttachmentErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Accepts a transit gateway attachment request for Network Firewall. When you accept the attachment request, Network Firewall creates the necessary routing components to enable traffic flow between the transit gateway and firewall endpoints. You must accept a transit gateway attachment to complete the creation of a transit gateway-attached firewall, unless auto-accept is enabled on the transit gateway. After acceptance, use DescribeFirewall to verify the firewall status. To reject an attachment instead of accepting it, use RejectNetworkFirewallTransitGatewayAttachment. It can take several minutes for the attachment acceptance to complete and the firewall to become available.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.network_firewall_transit_gateway_attachment.with_raw_response.accept_network_firewall_transit_gateway_attachment(
    XAmzTargetAwsNetworkFirewallNetworkFirewallTransitGatewayAttachmentApi.NETWORK_FIREWALL_20201112_ACCEPT_NETWORK_FIREWALL_TRANSIT_GATEWAY_ATTACHMENT,
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AcceptNetworkFirewallTransitGatewayAttachmentErrorBody
```

**Async**

```python
result = await async_client.network_firewall_transit_gateway_attachment.with_raw_response.accept_network_firewall_transit_gateway_attachment(
    XAmzTargetAwsNetworkFirewallNetworkFirewallTransitGatewayAttachmentApi.NETWORK_FIREWALL_20201112_ACCEPT_NETWORK_FIREWALL_TRANSIT_GATEWAY_ATTACHMENT,
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AcceptNetworkFirewallTransitGatewayAttachmentErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAwsNetworkFirewallNetworkFirewallTransitGatewayAttachmentApiOrStr](amazon_network_firewall/models/enums/x_amz_target_aws_network_firewall_network_firewall_transit_gateway_attachment_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_network_firewall/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_network_firewall/core/results.py)&#91;None, [AcceptNetworkFirewallTransitGatewayAttachmentErrorBody](amazon_network_firewall/errors/accept_network_firewall_transit_gateway_attachment_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[AcceptNetworkFirewallTransitGatewayAttachmentErrorBody](amazon_network_firewall/errors/accept_network_firewall_transit_gateway_attachment_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_network_firewall/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_network_firewall/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_network_firewall_transit_gateway_attachment(x_amz_target: XAmzTargetDeleteNetworkFirewallTransitGatewayAttachmentOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteNetworkFirewallTransitGatewayAttachmentErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a transit gateway attachment from a Network Firewall. Either the firewall owner or the transit gateway owner can delete the attachment. After you delete a transit gateway attachment, traffic will no longer flow through the firewall endpoints. After you initiate the delete operation, use DescribeFirewall to monitor the deletion status.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.network_firewall_transit_gateway_attachment.with_raw_response.delete_network_firewall_transit_gateway_attachment(
    XAmzTargetDeleteNetworkFirewallTransitGatewayAttachment.NETWORK_FIREWALL_20201112_DELETE_NETWORK_FIREWALL_TRANSIT_GATEWAY_ATTACHMENT,
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteNetworkFirewallTransitGatewayAttachmentErrorBody
```

**Async**

```python
result = await async_client.network_firewall_transit_gateway_attachment.with_raw_response.delete_network_firewall_transit_gateway_attachment(
    XAmzTargetDeleteNetworkFirewallTransitGatewayAttachment.NETWORK_FIREWALL_20201112_DELETE_NETWORK_FIREWALL_TRANSIT_GATEWAY_ATTACHMENT,
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteNetworkFirewallTransitGatewayAttachmentErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteNetworkFirewallTransitGatewayAttachmentOrStr](amazon_network_firewall/models/enums/x_amz_target_delete_network_firewall_transit_gateway_attachment.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_network_firewall/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_network_firewall/core/results.py)&#91;None, [DeleteNetworkFirewallTransitGatewayAttachmentErrorBody](amazon_network_firewall/errors/delete_network_firewall_transit_gateway_attachment_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteNetworkFirewallTransitGatewayAttachmentErrorBody](amazon_network_firewall/errors/delete_network_firewall_transit_gateway_attachment_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_network_firewall/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_network_firewall/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def reject_network_firewall_transit_gateway_attachment(x_amz_target: XAmzTargetRejectNetworkFirewallTransitGatewayAttachmentOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, RejectNetworkFirewallTransitGatewayAttachmentErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Rejects a transit gateway attachment request for Network Firewall. When you reject the attachment request, Network Firewall cancels the creation of routing components between the transit gateway and firewall endpoints. Only the transit gateway owner can reject the attachment. After rejection, no traffic will flow through the firewall endpoints for this attachment. Use DescribeFirewall to monitor the rejection status. To accept the attachment instead of rejecting it, use AcceptNetworkFirewallTransitGatewayAttachment. Once rejected, you cannot reverse this action. To establish connectivity, you must create a new transit gateway-attached firewall.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.network_firewall_transit_gateway_attachment.with_raw_response.reject_network_firewall_transit_gateway_attachment(
    XAmzTargetRejectNetworkFirewallTransitGatewayAttachment.NETWORK_FIREWALL_20201112_REJECT_NETWORK_FIREWALL_TRANSIT_GATEWAY_ATTACHMENT,
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RejectNetworkFirewallTransitGatewayAttachmentErrorBody
```

**Async**

```python
result = await async_client.network_firewall_transit_gateway_attachment.with_raw_response.reject_network_firewall_transit_gateway_attachment(
    XAmzTargetRejectNetworkFirewallTransitGatewayAttachment.NETWORK_FIREWALL_20201112_REJECT_NETWORK_FIREWALL_TRANSIT_GATEWAY_ATTACHMENT,
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RejectNetworkFirewallTransitGatewayAttachmentErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetRejectNetworkFirewallTransitGatewayAttachmentOrStr](amazon_network_firewall/models/enums/x_amz_target_reject_network_firewall_transit_gateway_attachment.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_network_firewall/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_network_firewall/core/results.py)&#91;None, [RejectNetworkFirewallTransitGatewayAttachmentErrorBody](amazon_network_firewall/errors/reject_network_firewall_transit_gateway_attachment_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[RejectNetworkFirewallTransitGatewayAttachmentErrorBody](amazon_network_firewall/errors/reject_network_firewall_transit_gateway_attachment_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_network_firewall/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_network_firewall/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Operations

> Source: [Operations](amazon_network_firewall/apis/operations.py)

<details>
<summary><code>def associate_availability_zones(x_amz_target: XAmzTargetAwsNetworkFirewallOperationsApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, AssociateAvailabilityZonesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Associates the specified Availability Zones with a transit gateway-attached firewall. For each Availability Zone, Network Firewall creates a firewall endpoint to process traffic. You can specify one or more Availability Zones where you want to deploy the firewall. After adding Availability Zones, you must update your transit gateway route tables to direct traffic through the new firewall endpoints. Use DescribeFirewall to monitor the status of the new endpoints.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.associate_availability_zones(
    XAmzTargetAwsNetworkFirewallOperationsApi.NETWORK_FIREWALL_20201112_ASSOCIATE_AVAILABILITY_ZONES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AssociateAvailabilityZonesErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.associate_availability_zones(
    XAmzTargetAwsNetworkFirewallOperationsApi.NETWORK_FIREWALL_20201112_ASSOCIATE_AVAILABILITY_ZONES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AssociateAvailabilityZonesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAwsNetworkFirewallOperationsApiOrStr](amazon_network_firewall/models/enums/x_amz_target_aws_network_firewall_operations_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_network_firewall/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_network_firewall/core/results.py)&#91;None, [AssociateAvailabilityZonesErrorBody](amazon_network_firewall/errors/associate_availability_zones_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[AssociateAvailabilityZonesErrorBody](amazon_network_firewall/errors/associate_availability_zones_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_network_firewall/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_network_firewall/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def attach_rule_groups_to_proxy_configuration(x_amz_target: XAmzTargetAttachRuleGroupsToProxyConfigurationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, AttachRuleGroupsToProxyConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Attaches ProxyRuleGroup resources to a ProxyConfiguration A Proxy Configuration defines the monitoring and protection behavior for a Proxy. The details of the behavior are defined in the rule groups that you add to your configuration.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.attach_rule_groups_to_proxy_configuration(
    XAmzTargetAttachRuleGroupsToProxyConfiguration.NETWORK_FIREWALL_20201112_ATTACH_RULE_GROUPS_TO_PROXY_CONFIGURATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AttachRuleGroupsToProxyConfigurationErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.attach_rule_groups_to_proxy_configuration(
    XAmzTargetAttachRuleGroupsToProxyConfiguration.NETWORK_FIREWALL_20201112_ATTACH_RULE_GROUPS_TO_PROXY_CONFIGURATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AttachRuleGroupsToProxyConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAttachRuleGroupsToProxyConfigurationOrStr](amazon_network_firewall/models/enums/x_amz_target_attach_rule_groups_to_proxy_configuration.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_network_firewall/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_network_firewall/core/results.py)&#91;None, [AttachRuleGroupsToProxyConfigurationErrorBody](amazon_network_firewall/errors/attach_rule_groups_to_proxy_configuration_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[AttachRuleGroupsToProxyConfigurationErrorBody](amazon_network_firewall/errors/attach_rule_groups_to_proxy_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_network_firewall/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_network_firewall/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_firewall_metadata(x_amz_target: XAmzTargetDescribeFirewallMetadataOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeFirewallMetadataErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the high-level information about a firewall, including the Availability Zones where the Firewall is currently in use.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.describe_firewall_metadata(
    XAmzTargetDescribeFirewallMetadata.NETWORK_FIREWALL_20201112_DESCRIBE_FIREWALL_METADATA
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeFirewallMetadataErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.describe_firewall_metadata(
    XAmzTargetDescribeFirewallMetadata.NETWORK_FIREWALL_20201112_DESCRIBE_FIREWALL_METADATA
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeFirewallMetadataErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeFirewallMetadataOrStr](amazon_network_firewall/models/enums/x_amz_target_describe_firewall_metadata.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_network_firewall/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_network_firewall/core/results.py)&#91;None, [DescribeFirewallMetadataErrorBody](amazon_network_firewall/errors/describe_firewall_metadata_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeFirewallMetadataErrorBody](amazon_network_firewall/errors/describe_firewall_metadata_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_network_firewall/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_network_firewall/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_flow_operation(x_amz_target: XAmzTargetDescribeFlowOperationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeFlowOperationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns key information about a specific flow operation.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.describe_flow_operation(
    XAmzTargetDescribeFlowOperation.NETWORK_FIREWALL_20201112_DESCRIBE_FLOW_OPERATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeFlowOperationErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.describe_flow_operation(
    XAmzTargetDescribeFlowOperation.NETWORK_FIREWALL_20201112_DESCRIBE_FLOW_OPERATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeFlowOperationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeFlowOperationOrStr](amazon_network_firewall/models/enums/x_amz_target_describe_flow_operation.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_network_firewall/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_network_firewall/core/results.py)&#91;None, [DescribeFlowOperationErrorBody](amazon_network_firewall/errors/describe_flow_operation_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeFlowOperationErrorBody](amazon_network_firewall/errors/describe_flow_operation_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_network_firewall/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_network_firewall/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_rule_group_summary(x_amz_target: XAmzTargetDescribeRuleGroupSummaryOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeRuleGroupSummaryErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns detailed information for a stateful rule group. For active threat defense Amazon Web Services managed rule groups, this operation provides insight into the protections enabled by the rule group, based on Suricata rule metadata fields. Summaries are available for rule groups you manage and for active threat defense Amazon Web Services managed rule groups. To modify how threat information appears in summaries, use the SummaryConfiguration parameter in UpdateRuleGroup.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.describe_rule_group_summary(
    XAmzTargetDescribeRuleGroupSummary.NETWORK_FIREWALL_20201112_DESCRIBE_RULE_GROUP_SUMMARY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeRuleGroupSummaryErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.describe_rule_group_summary(
    XAmzTargetDescribeRuleGroupSummary.NETWORK_FIREWALL_20201112_DESCRIBE_RULE_GROUP_SUMMARY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeRuleGroupSummaryErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeRuleGroupSummaryOrStr](amazon_network_firewall/models/enums/x_amz_target_describe_rule_group_summary.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_network_firewall/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_network_firewall/core/results.py)&#91;None, [DescribeRuleGroupSummaryErrorBody](amazon_network_firewall/errors/describe_rule_group_summary_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeRuleGroupSummaryErrorBody](amazon_network_firewall/errors/describe_rule_group_summary_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_network_firewall/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_network_firewall/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def detach_rule_groups_from_proxy_configuration(x_amz_target: XAmzTargetDetachRuleGroupsFromProxyConfigurationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DetachRuleGroupsFromProxyConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Detaches ProxyRuleGroup resources from a ProxyConfiguration A Proxy Configuration defines the monitoring and protection behavior for a Proxy. The details of the behavior are defined in the rule groups that you add to your configuration.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.detach_rule_groups_from_proxy_configuration(
    XAmzTargetDetachRuleGroupsFromProxyConfiguration.NETWORK_FIREWALL_20201112_DETACH_RULE_GROUPS_FROM_PROXY_CONFIGURATION,
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DetachRuleGroupsFromProxyConfigurationErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.detach_rule_groups_from_proxy_configuration(
    XAmzTargetDetachRuleGroupsFromProxyConfiguration.NETWORK_FIREWALL_20201112_DETACH_RULE_GROUPS_FROM_PROXY_CONFIGURATION,
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DetachRuleGroupsFromProxyConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDetachRuleGroupsFromProxyConfigurationOrStr](amazon_network_firewall/models/enums/x_amz_target_detach_rule_groups_from_proxy_configuration.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_network_firewall/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_network_firewall/core/results.py)&#91;None, [DetachRuleGroupsFromProxyConfigurationErrorBody](amazon_network_firewall/errors/detach_rule_groups_from_proxy_configuration_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DetachRuleGroupsFromProxyConfigurationErrorBody](amazon_network_firewall/errors/detach_rule_groups_from_proxy_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_network_firewall/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_network_firewall/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def disassociate_availability_zones(x_amz_target: XAmzTargetDisassociateAvailabilityZonesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DisassociateAvailabilityZonesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Removes the specified Availability Zone associations from a transit gateway-attached firewall. This removes the firewall endpoints from these Availability Zones and stops traffic filtering in those zones. Before removing an Availability Zone, ensure you've updated your transit gateway route tables to redirect traffic appropriately. If AvailabilityZoneChangeProtection is enabled, you must first disable it using UpdateAvailabilityZoneChangeProtection. To verify the status of your Availability Zone changes, use DescribeFirewall.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.disassociate_availability_zones(
    XAmzTargetDisassociateAvailabilityZones.NETWORK_FIREWALL_20201112_DISASSOCIATE_AVAILABILITY_ZONES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DisassociateAvailabilityZonesErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.disassociate_availability_zones(
    XAmzTargetDisassociateAvailabilityZones.NETWORK_FIREWALL_20201112_DISASSOCIATE_AVAILABILITY_ZONES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DisassociateAvailabilityZonesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDisassociateAvailabilityZonesOrStr](amazon_network_firewall/models/enums/x_amz_target_disassociate_availability_zones.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_network_firewall/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_network_firewall/core/results.py)&#91;None, [DisassociateAvailabilityZonesErrorBody](amazon_network_firewall/errors/disassociate_availability_zones_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DisassociateAvailabilityZonesErrorBody](amazon_network_firewall/errors/disassociate_availability_zones_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_network_firewall/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_network_firewall/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_analysis_report_results(x_amz_target: XAmzTargetGetAnalysisReportResultsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetAnalysisReportResultsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

The results of a COMPLETED analysis report generated with StartAnalysisReport. For more information, see AnalysisTypeReportResult.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_analysis_report_results(
    XAmzTargetGetAnalysisReportResults.NETWORK_FIREWALL_20201112_GET_ANALYSIS_REPORT_RESULTS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAnalysisReportResultsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_analysis_report_results(
    XAmzTargetGetAnalysisReportResults.NETWORK_FIREWALL_20201112_GET_ANALYSIS_REPORT_RESULTS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAnalysisReportResultsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetAnalysisReportResultsOrStr](amazon_network_firewall/models/enums/x_amz_target_get_analysis_report_results.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_network_firewall/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_network_firewall/core/results.py)&#91;None, [GetAnalysisReportResultsErrorBody](amazon_network_firewall/errors/get_analysis_report_results_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetAnalysisReportResultsErrorBody](amazon_network_firewall/errors/get_analysis_report_results_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_network_firewall/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_network_firewall/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_analysis_reports(x_amz_target: XAmzTargetListAnalysisReportsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListAnalysisReportsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of all traffic analysis reports generated within the last 30 days.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_analysis_reports(
    XAmzTargetListAnalysisReports.NETWORK_FIREWALL_20201112_LIST_ANALYSIS_REPORTS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListAnalysisReportsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_analysis_reports(
    XAmzTargetListAnalysisReports.NETWORK_FIREWALL_20201112_LIST_ANALYSIS_REPORTS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListAnalysisReportsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListAnalysisReportsOrStr](amazon_network_firewall/models/enums/x_amz_target_list_analysis_reports.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_network_firewall/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_network_firewall/core/results.py)&#91;None, [ListAnalysisReportsErrorBody](amazon_network_firewall/errors/list_analysis_reports_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListAnalysisReportsErrorBody](amazon_network_firewall/errors/list_analysis_reports_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_network_firewall/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_network_firewall/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_firewall_policies_v2(x_amz_target: XAmzTargetListFirewallPoliciesV2OrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListFirewallPoliciesV2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves the metadata for the Next Generation policies that you have defined. Depending on your setting for max results and the number of firewall policies, a single call might not return the full list.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_firewall_policies_v2(
    XAmzTargetListFirewallPoliciesV2.NETWORK_FIREWALL_20201112_LIST_FIREWALL_POLICIES_V2
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListFirewallPoliciesV2ErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_firewall_policies_v2(
    XAmzTargetListFirewallPoliciesV2.NETWORK_FIREWALL_20201112_LIST_FIREWALL_POLICIES_V2
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListFirewallPoliciesV2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListFirewallPoliciesV2OrStr](amazon_network_firewall/models/enums/x_amz_target_list_firewall_policies_v2.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_network_firewall/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_network_firewall/core/results.py)&#91;None, [ListFirewallPoliciesV2ErrorBody](amazon_network_firewall/errors/list_firewall_policies_v2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListFirewallPoliciesV2ErrorBody](amazon_network_firewall/errors/list_firewall_policies_v2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_network_firewall/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_network_firewall/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_flow_operation_results(x_amz_target: XAmzTargetListFlowOperationResultsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListFlowOperationResultsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the results of a specific flow operation. Flow operations let you manage the flows tracked in the flow table, also known as the firewall table. A flow is network traffic that is monitored by a firewall, either by stateful or stateless rules. For traffic to be considered part of a flow, it must share Destination, DestinationPort, Direction, Protocol, Source, and SourcePort.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_flow_operation_results(
    XAmzTargetListFlowOperationResults.NETWORK_FIREWALL_20201112_LIST_FLOW_OPERATION_RESULTS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListFlowOperationResultsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_flow_operation_results(
    XAmzTargetListFlowOperationResults.NETWORK_FIREWALL_20201112_LIST_FLOW_OPERATION_RESULTS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListFlowOperationResultsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListFlowOperationResultsOrStr](amazon_network_firewall/models/enums/x_amz_target_list_flow_operation_results.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_network_firewall/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_network_firewall/core/results.py)&#91;None, [ListFlowOperationResultsErrorBody](amazon_network_firewall/errors/list_flow_operation_results_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListFlowOperationResultsErrorBody](amazon_network_firewall/errors/list_flow_operation_results_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_network_firewall/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_network_firewall/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_flow_operations(x_amz_target: XAmzTargetListFlowOperationsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListFlowOperationsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of all flow operations ran in a specific firewall. You can optionally narrow the request scope by specifying the operation type or Availability Zone associated with a firewall's flow operations. Flow operations let you manage the flows tracked in the flow table, also known as the firewall table. A flow is network traffic that is monitored by a firewall, either by stateful or stateless rules. For traffic to be considered part of a flow, it must share Destination, DestinationPort, Direction, Protocol, Source, and SourcePort.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_flow_operations(
    XAmzTargetListFlowOperations.NETWORK_FIREWALL_20201112_LIST_FLOW_OPERATIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListFlowOperationsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_flow_operations(
    XAmzTargetListFlowOperations.NETWORK_FIREWALL_20201112_LIST_FLOW_OPERATIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListFlowOperationsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListFlowOperationsOrStr](amazon_network_firewall/models/enums/x_amz_target_list_flow_operations.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_network_firewall/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_network_firewall/core/results.py)&#91;None, [ListFlowOperationsErrorBody](amazon_network_firewall/errors/list_flow_operations_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListFlowOperationsErrorBody](amazon_network_firewall/errors/list_flow_operations_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_network_firewall/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_network_firewall/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def start_analysis_report(x_amz_target: XAmzTargetStartAnalysisReportOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, StartAnalysisReportErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Generates a traffic analysis report for the timeframe and traffic type you specify. For information on the contents of a traffic analysis report, see AnalysisReport.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.start_analysis_report(
    XAmzTargetStartAnalysisReport.NETWORK_FIREWALL_20201112_START_ANALYSIS_REPORT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartAnalysisReportErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.start_analysis_report(
    XAmzTargetStartAnalysisReport.NETWORK_FIREWALL_20201112_START_ANALYSIS_REPORT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartAnalysisReportErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetStartAnalysisReportOrStr](amazon_network_firewall/models/enums/x_amz_target_start_analysis_report.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_network_firewall/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_network_firewall/core/results.py)&#91;None, [StartAnalysisReportErrorBody](amazon_network_firewall/errors/start_analysis_report_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[StartAnalysisReportErrorBody](amazon_network_firewall/errors/start_analysis_report_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_network_firewall/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_network_firewall/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def start_flow_capture(x_amz_target: XAmzTargetStartFlowCaptureOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, StartFlowCaptureErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Begins capturing the flows in a firewall, according to the filters you define. Captures are similar, but not identical to snapshots. Capture operations provide visibility into flows that are not closed and are tracked by a firewall's flow table. Unlike snapshots, captures are a time-boxed view. A flow is network traffic that is monitored by a firewall, either by stateful or stateless rules. For traffic to be considered part of a flow, it must share Destination, DestinationPort, Direction, Protocol, Source, and SourcePort. To avoid encountering operation limits, you should avoid starting captures with broad filters, like wide IP ranges. Instead, we recommend you define more specific criteria with FlowFilters, like narrow IP ranges, ports, or protocols.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.start_flow_capture(
    XAmzTargetStartFlowCapture.NETWORK_FIREWALL_20201112_START_FLOW_CAPTURE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartFlowCaptureErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.start_flow_capture(
    XAmzTargetStartFlowCapture.NETWORK_FIREWALL_20201112_START_FLOW_CAPTURE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartFlowCaptureErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetStartFlowCaptureOrStr](amazon_network_firewall/models/enums/x_amz_target_start_flow_capture.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_network_firewall/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_network_firewall/core/results.py)&#91;None, [StartFlowCaptureErrorBody](amazon_network_firewall/errors/start_flow_capture_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[StartFlowCaptureErrorBody](amazon_network_firewall/errors/start_flow_capture_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_network_firewall/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_network_firewall/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def start_flow_flush(x_amz_target: XAmzTargetStartFlowFlushOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, StartFlowFlushErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Begins the flushing of traffic from the firewall, according to the filters you define. When the operation starts, impacted flows are temporarily marked as timed out before the Suricata engine prunes, or flushes, the flows from the firewall table. While the flush completes, impacted flows are processed as midstream traffic. This may result in a temporary increase in midstream traffic metrics. We recommend that you double check your stream exception policy before you perform a flush operation.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.start_flow_flush(
    XAmzTargetStartFlowFlush.NETWORK_FIREWALL_20201112_START_FLOW_FLUSH
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartFlowFlushErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.start_flow_flush(
    XAmzTargetStartFlowFlush.NETWORK_FIREWALL_20201112_START_FLOW_FLUSH
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartFlowFlushErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetStartFlowFlushOrStr](amazon_network_firewall/models/enums/x_amz_target_start_flow_flush.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_network_firewall/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_network_firewall/core/results.py)&#91;None, [StartFlowFlushErrorBody](amazon_network_firewall/errors/start_flow_flush_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[StartFlowFlushErrorBody](amazon_network_firewall/errors/start_flow_flush_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_network_firewall/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_network_firewall/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_availability_zone_change_protection(x_amz_target: XAmzTargetUpdateAvailabilityZoneChangeProtectionOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateAvailabilityZoneChangeProtectionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Modifies the AvailabilityZoneChangeProtection setting for a transit gateway-attached firewall. When enabled, this setting prevents accidental changes to the firewall's Availability Zone configuration. This helps protect against disrupting traffic flow in production environments. When enabled, you must disable this protection before using AssociateAvailabilityZones or DisassociateAvailabilityZones to modify the firewall's Availability Zone configuration.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.update_availability_zone_change_protection(
    XAmzTargetUpdateAvailabilityZoneChangeProtection.NETWORK_FIREWALL_20201112_UPDATE_AVAILABILITY_ZONE_CHANGE_PROTECTION,
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateAvailabilityZoneChangeProtectionErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.update_availability_zone_change_protection(
    XAmzTargetUpdateAvailabilityZoneChangeProtection.NETWORK_FIREWALL_20201112_UPDATE_AVAILABILITY_ZONE_CHANGE_PROTECTION,
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateAvailabilityZoneChangeProtectionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateAvailabilityZoneChangeProtectionOrStr](amazon_network_firewall/models/enums/x_amz_target_update_availability_zone_change_protection.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_network_firewall/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_network_firewall/core/results.py)&#91;None, [UpdateAvailabilityZoneChangeProtectionErrorBody](amazon_network_firewall/errors/update_availability_zone_change_protection_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateAvailabilityZoneChangeProtectionErrorBody](amazon_network_firewall/errors/update_availability_zone_change_protection_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_network_firewall/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_network_firewall/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_firewall_analysis_settings(x_amz_target: XAmzTargetUpdateFirewallAnalysisSettingsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateFirewallAnalysisSettingsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Enables specific types of firewall analysis on a specific firewall you define.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.update_firewall_analysis_settings(
    XAmzTargetUpdateFirewallAnalysisSettings.NETWORK_FIREWALL_20201112_UPDATE_FIREWALL_ANALYSIS_SETTINGS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateFirewallAnalysisSettingsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.update_firewall_analysis_settings(
    XAmzTargetUpdateFirewallAnalysisSettings.NETWORK_FIREWALL_20201112_UPDATE_FIREWALL_ANALYSIS_SETTINGS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateFirewallAnalysisSettingsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateFirewallAnalysisSettingsOrStr](amazon_network_firewall/models/enums/x_amz_target_update_firewall_analysis_settings.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_network_firewall/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_network_firewall/core/results.py)&#91;None, [UpdateFirewallAnalysisSettingsErrorBody](amazon_network_firewall/errors/update_firewall_analysis_settings_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateFirewallAnalysisSettingsErrorBody](amazon_network_firewall/errors/update_firewall_analysis_settings_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_network_firewall/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_network_firewall/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_proxy_rule_group_priorities(x_amz_target: XAmzTargetUpdateProxyRuleGroupPrioritiesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateProxyRuleGroupPrioritiesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates proxy rule group priorities within a proxy configuration.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.update_proxy_rule_group_priorities(
    XAmzTargetUpdateProxyRuleGroupPriorities.NETWORK_FIREWALL_20201112_UPDATE_PROXY_RULE_GROUP_PRIORITIES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateProxyRuleGroupPrioritiesErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.update_proxy_rule_group_priorities(
    XAmzTargetUpdateProxyRuleGroupPriorities.NETWORK_FIREWALL_20201112_UPDATE_PROXY_RULE_GROUP_PRIORITIES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateProxyRuleGroupPrioritiesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateProxyRuleGroupPrioritiesOrStr](amazon_network_firewall/models/enums/x_amz_target_update_proxy_rule_group_priorities.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_network_firewall/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_network_firewall/core/results.py)&#91;None, [UpdateProxyRuleGroupPrioritiesErrorBody](amazon_network_firewall/errors/update_proxy_rule_group_priorities_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateProxyRuleGroupPrioritiesErrorBody](amazon_network_firewall/errors/update_proxy_rule_group_priorities_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_network_firewall/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_network_firewall/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_proxy_rule_priorities(x_amz_target: XAmzTargetUpdateProxyRulePrioritiesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateProxyRulePrioritiesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates proxy rule priorities within a proxy rule group.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.update_proxy_rule_priorities(
    XAmzTargetUpdateProxyRulePriorities.NETWORK_FIREWALL_20201112_UPDATE_PROXY_RULE_PRIORITIES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateProxyRulePrioritiesErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.update_proxy_rule_priorities(
    XAmzTargetUpdateProxyRulePriorities.NETWORK_FIREWALL_20201112_UPDATE_PROXY_RULE_PRIORITIES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateProxyRulePrioritiesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateProxyRulePrioritiesOrStr](amazon_network_firewall/models/enums/x_amz_target_update_proxy_rule_priorities.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_network_firewall/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_network_firewall/core/results.py)&#91;None, [UpdateProxyRulePrioritiesErrorBody](amazon_network_firewall/errors/update_proxy_rule_priorities_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateProxyRulePrioritiesErrorBody](amazon_network_firewall/errors/update_proxy_rule_priorities_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_network_firewall/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_network_firewall/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_proxy_settings(x_amz_target: XAmzTargetUpdateProxySettingsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateProxySettingsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Modifies the proxy listener configuration of a proxy mode firewall. Proxy mode firewalls are created with NoSourcePreservation set to TRUE. Use this operation to change the ports and protocols on which the firewall's proxy listens for traffic.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.update_proxy_settings(
    XAmzTargetUpdateProxySettings.NETWORK_FIREWALL_20201112_UPDATE_PROXY_SETTINGS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateProxySettingsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.update_proxy_settings(
    XAmzTargetUpdateProxySettings.NETWORK_FIREWALL_20201112_UPDATE_PROXY_SETTINGS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateProxySettingsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateProxySettingsOrStr](amazon_network_firewall/models/enums/x_amz_target_update_proxy_settings.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_network_firewall/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_network_firewall/core/results.py)&#91;None, [UpdateProxySettingsErrorBody](amazon_network_firewall/errors/update_proxy_settings_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateProxySettingsErrorBody](amazon_network_firewall/errors/update_proxy_settings_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_network_firewall/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_network_firewall/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## ProxyApi

> Source: [ProxyApi](amazon_network_firewall/apis/proxy_api.py)

<details>
<summary><code>def create_proxy(x_amz_target: XAmzTargetAwsNetworkFirewallProxyApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateProxyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates an Network Firewall Proxy Attaches a Proxy configuration to a NAT Gateway. To manage a proxy's tags, use the standard Amazon Web Services resource tagging operations, ListTagsForResource, TagResource, and UntagResource. To retrieve information about proxies, use ListProxies and DescribeProxy.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.proxy_api.with_raw_response.create_proxy(
    XAmzTargetAwsNetworkFirewallProxyApi.NETWORK_FIREWALL_20201112_CREATE_PROXY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateProxyErrorBody
```

**Async**

```python
result = await async_client.proxy_api.with_raw_response.create_proxy(
    XAmzTargetAwsNetworkFirewallProxyApi.NETWORK_FIREWALL_20201112_CREATE_PROXY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateProxyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAwsNetworkFirewallProxyApiOrStr](amazon_network_firewall/models/enums/x_amz_target_aws_network_firewall_proxy_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_network_firewall/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_network_firewall/core/results.py)&#91;None, [CreateProxyErrorBody](amazon_network_firewall/errors/create_proxy_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateProxyErrorBody](amazon_network_firewall/errors/create_proxy_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_network_firewall/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_network_firewall/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_proxy(x_amz_target: XAmzTargetDeleteProxyOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteProxyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the specified Proxy. Detaches a Proxy configuration from a NAT Gateway.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.proxy_api.with_raw_response.delete_proxy(XAmzTargetDeleteProxy.NETWORK_FIREWALL_20201112_DELETE_PROXY)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteProxyErrorBody
```

**Async**

```python
result = await async_client.proxy_api.with_raw_response.delete_proxy(
    XAmzTargetDeleteProxy.NETWORK_FIREWALL_20201112_DELETE_PROXY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteProxyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteProxyOrStr](amazon_network_firewall/models/enums/x_amz_target_delete_proxy.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_network_firewall/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_network_firewall/core/results.py)&#91;None, [DeleteProxyErrorBody](amazon_network_firewall/errors/delete_proxy_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteProxyErrorBody](amazon_network_firewall/errors/delete_proxy_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_network_firewall/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_network_firewall/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_proxy(x_amz_target: XAmzTargetDescribeProxyOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeProxyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the data objects for the specified proxy.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.proxy_api.with_raw_response.describe_proxy(
    XAmzTargetDescribeProxy.NETWORK_FIREWALL_20201112_DESCRIBE_PROXY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeProxyErrorBody
```

**Async**

```python
result = await async_client.proxy_api.with_raw_response.describe_proxy(
    XAmzTargetDescribeProxy.NETWORK_FIREWALL_20201112_DESCRIBE_PROXY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeProxyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeProxyOrStr](amazon_network_firewall/models/enums/x_amz_target_describe_proxy.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_network_firewall/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_network_firewall/core/results.py)&#91;None, [DescribeProxyErrorBody](amazon_network_firewall/errors/describe_proxy_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeProxyErrorBody](amazon_network_firewall/errors/describe_proxy_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_network_firewall/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_network_firewall/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_proxies(x_amz_target: XAmzTargetListProxiesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListProxiesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves the metadata for the proxies that you have defined. Depending on your setting for max results and the number of proxies, a single call might not return the full list.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.proxy_api.with_raw_response.list_proxies(XAmzTargetListProxies.NETWORK_FIREWALL_20201112_LIST_PROXIES)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListProxiesErrorBody
```

**Async**

```python
result = await async_client.proxy_api.with_raw_response.list_proxies(
    XAmzTargetListProxies.NETWORK_FIREWALL_20201112_LIST_PROXIES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListProxiesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListProxiesOrStr](amazon_network_firewall/models/enums/x_amz_target_list_proxies.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_network_firewall/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_network_firewall/core/results.py)&#91;None, [ListProxiesErrorBody](amazon_network_firewall/errors/list_proxies_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListProxiesErrorBody](amazon_network_firewall/errors/list_proxies_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_network_firewall/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_network_firewall/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_proxy(x_amz_target: XAmzTargetUpdateProxyOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateProxyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the properties of the specified proxy.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.proxy_api.with_raw_response.update_proxy(XAmzTargetUpdateProxy.NETWORK_FIREWALL_20201112_UPDATE_PROXY)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateProxyErrorBody
```

**Async**

```python
result = await async_client.proxy_api.with_raw_response.update_proxy(
    XAmzTargetUpdateProxy.NETWORK_FIREWALL_20201112_UPDATE_PROXY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateProxyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateProxyOrStr](amazon_network_firewall/models/enums/x_amz_target_update_proxy.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_network_firewall/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_network_firewall/core/results.py)&#91;None, [UpdateProxyErrorBody](amazon_network_firewall/errors/update_proxy_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateProxyErrorBody](amazon_network_firewall/errors/update_proxy_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_network_firewall/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_network_firewall/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## ProxyConfigurationApi

> Source: [ProxyConfigurationApi](amazon_network_firewall/apis/proxy_configuration_api.py)

<details>
<summary><code>def create_proxy_configuration(x_amz_target: XAmzTargetAwsNetworkFirewallProxyConfigurationApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateProxyConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates an Network Firewall ProxyConfiguration A Proxy Configuration defines the monitoring and protection behavior for a Proxy. The details of the behavior are defined in the rule groups that you add to your configuration. To manage a proxy configuration's tags, use the standard Amazon Web Services resource tagging operations, ListTagsForResource, TagResource, and UntagResource. To retrieve information about proxies, use ListProxyConfigurations and DescribeProxyConfiguration.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.proxy_configuration_api.with_raw_response.create_proxy_configuration(
    XAmzTargetAwsNetworkFirewallProxyConfigurationApi.NETWORK_FIREWALL_20201112_CREATE_PROXY_CONFIGURATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateProxyConfigurationErrorBody
```

**Async**

```python
result = await async_client.proxy_configuration_api.with_raw_response.create_proxy_configuration(
    XAmzTargetAwsNetworkFirewallProxyConfigurationApi.NETWORK_FIREWALL_20201112_CREATE_PROXY_CONFIGURATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateProxyConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAwsNetworkFirewallProxyConfigurationApiOrStr](amazon_network_firewall/models/enums/x_amz_target_aws_network_firewall_proxy_configuration_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_network_firewall/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_network_firewall/core/results.py)&#91;None, [CreateProxyConfigurationErrorBody](amazon_network_firewall/errors/create_proxy_configuration_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateProxyConfigurationErrorBody](amazon_network_firewall/errors/create_proxy_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_network_firewall/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_network_firewall/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_proxy_configuration(x_amz_target: XAmzTargetDeleteProxyConfigurationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteProxyConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the specified ProxyConfiguration.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.proxy_configuration_api.with_raw_response.delete_proxy_configuration(
    XAmzTargetDeleteProxyConfiguration.NETWORK_FIREWALL_20201112_DELETE_PROXY_CONFIGURATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteProxyConfigurationErrorBody
```

**Async**

```python
result = await async_client.proxy_configuration_api.with_raw_response.delete_proxy_configuration(
    XAmzTargetDeleteProxyConfiguration.NETWORK_FIREWALL_20201112_DELETE_PROXY_CONFIGURATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteProxyConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteProxyConfigurationOrStr](amazon_network_firewall/models/enums/x_amz_target_delete_proxy_configuration.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_network_firewall/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_network_firewall/core/results.py)&#91;None, [DeleteProxyConfigurationErrorBody](amazon_network_firewall/errors/delete_proxy_configuration_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteProxyConfigurationErrorBody](amazon_network_firewall/errors/delete_proxy_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_network_firewall/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_network_firewall/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_proxy_configuration(x_amz_target: XAmzTargetDescribeProxyConfigurationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeProxyConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the data objects for the specified proxy configuration.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.proxy_configuration_api.with_raw_response.describe_proxy_configuration(
    XAmzTargetDescribeProxyConfiguration.NETWORK_FIREWALL_20201112_DESCRIBE_PROXY_CONFIGURATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeProxyConfigurationErrorBody
```

**Async**

```python
result = await async_client.proxy_configuration_api.with_raw_response.describe_proxy_configuration(
    XAmzTargetDescribeProxyConfiguration.NETWORK_FIREWALL_20201112_DESCRIBE_PROXY_CONFIGURATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeProxyConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeProxyConfigurationOrStr](amazon_network_firewall/models/enums/x_amz_target_describe_proxy_configuration.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_network_firewall/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_network_firewall/core/results.py)&#91;None, [DescribeProxyConfigurationErrorBody](amazon_network_firewall/errors/describe_proxy_configuration_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeProxyConfigurationErrorBody](amazon_network_firewall/errors/describe_proxy_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_network_firewall/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_network_firewall/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_proxy_configurations(x_amz_target: XAmzTargetListProxyConfigurationsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListProxyConfigurationsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves the metadata for the proxy configuration that you have defined. Depending on your setting for max results and the number of proxy configurations, a single call might not return the full list.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.proxy_configuration_api.with_raw_response.list_proxy_configurations(
    XAmzTargetListProxyConfigurations.NETWORK_FIREWALL_20201112_LIST_PROXY_CONFIGURATIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListProxyConfigurationsErrorBody
```

**Async**

```python
result = await async_client.proxy_configuration_api.with_raw_response.list_proxy_configurations(
    XAmzTargetListProxyConfigurations.NETWORK_FIREWALL_20201112_LIST_PROXY_CONFIGURATIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListProxyConfigurationsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListProxyConfigurationsOrStr](amazon_network_firewall/models/enums/x_amz_target_list_proxy_configurations.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_network_firewall/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_network_firewall/core/results.py)&#91;None, [ListProxyConfigurationsErrorBody](amazon_network_firewall/errors/list_proxy_configurations_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListProxyConfigurationsErrorBody](amazon_network_firewall/errors/list_proxy_configurations_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_network_firewall/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_network_firewall/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_proxy_configuration(x_amz_target: XAmzTargetUpdateProxyConfigurationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateProxyConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the properties of the specified proxy configuration.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.proxy_configuration_api.with_raw_response.update_proxy_configuration(
    XAmzTargetUpdateProxyConfiguration.NETWORK_FIREWALL_20201112_UPDATE_PROXY_CONFIGURATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateProxyConfigurationErrorBody
```

**Async**

```python
result = await async_client.proxy_configuration_api.with_raw_response.update_proxy_configuration(
    XAmzTargetUpdateProxyConfiguration.NETWORK_FIREWALL_20201112_UPDATE_PROXY_CONFIGURATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateProxyConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateProxyConfigurationOrStr](amazon_network_firewall/models/enums/x_amz_target_update_proxy_configuration.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_network_firewall/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_network_firewall/core/results.py)&#91;None, [UpdateProxyConfigurationErrorBody](amazon_network_firewall/errors/update_proxy_configuration_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateProxyConfigurationErrorBody](amazon_network_firewall/errors/update_proxy_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_network_firewall/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_network_firewall/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## ProxyRuleApi

> Source: [ProxyRuleApi](amazon_network_firewall/apis/proxy_rule_api.py)

<details>
<summary><code>def create_proxy_rules(x_amz_target: XAmzTargetAwsNetworkFirewallProxyRuleApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateProxyRulesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates Network Firewall ProxyRule resources. Attaches new proxy rule(s) to an existing proxy rule group. To retrieve information about individual proxy rules, use DescribeProxyRuleGroup and DescribeProxyRule.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.proxy_rule_api.with_raw_response.create_proxy_rules(
    XAmzTargetAwsNetworkFirewallProxyRuleApi.NETWORK_FIREWALL_20201112_CREATE_PROXY_RULES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateProxyRulesErrorBody
```

**Async**

```python
result = await async_client.proxy_rule_api.with_raw_response.create_proxy_rules(
    XAmzTargetAwsNetworkFirewallProxyRuleApi.NETWORK_FIREWALL_20201112_CREATE_PROXY_RULES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateProxyRulesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAwsNetworkFirewallProxyRuleApiOrStr](amazon_network_firewall/models/enums/x_amz_target_aws_network_firewall_proxy_rule_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_network_firewall/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_network_firewall/core/results.py)&#91;None, [CreateProxyRulesErrorBody](amazon_network_firewall/errors/create_proxy_rules_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateProxyRulesErrorBody](amazon_network_firewall/errors/create_proxy_rules_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_network_firewall/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_network_firewall/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_proxy_rules(x_amz_target: XAmzTargetDeleteProxyRulesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteProxyRulesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the specified ProxyRule(s). currently attached to a ProxyRuleGroup

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.proxy_rule_api.with_raw_response.delete_proxy_rules(
    XAmzTargetDeleteProxyRules.NETWORK_FIREWALL_20201112_DELETE_PROXY_RULES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteProxyRulesErrorBody
```

**Async**

```python
result = await async_client.proxy_rule_api.with_raw_response.delete_proxy_rules(
    XAmzTargetDeleteProxyRules.NETWORK_FIREWALL_20201112_DELETE_PROXY_RULES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteProxyRulesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteProxyRulesOrStr](amazon_network_firewall/models/enums/x_amz_target_delete_proxy_rules.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_network_firewall/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_network_firewall/core/results.py)&#91;None, [DeleteProxyRulesErrorBody](amazon_network_firewall/errors/delete_proxy_rules_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteProxyRulesErrorBody](amazon_network_firewall/errors/delete_proxy_rules_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_network_firewall/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_network_firewall/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_proxy_rule(x_amz_target: XAmzTargetDescribeProxyRuleOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeProxyRuleErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the data objects for the specified proxy configuration for the specified proxy rule group.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.proxy_rule_api.with_raw_response.describe_proxy_rule(
    XAmzTargetDescribeProxyRule.NETWORK_FIREWALL_20201112_DESCRIBE_PROXY_RULE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeProxyRuleErrorBody
```

**Async**

```python
result = await async_client.proxy_rule_api.with_raw_response.describe_proxy_rule(
    XAmzTargetDescribeProxyRule.NETWORK_FIREWALL_20201112_DESCRIBE_PROXY_RULE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeProxyRuleErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeProxyRuleOrStr](amazon_network_firewall/models/enums/x_amz_target_describe_proxy_rule.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_network_firewall/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_network_firewall/core/results.py)&#91;None, [DescribeProxyRuleErrorBody](amazon_network_firewall/errors/describe_proxy_rule_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeProxyRuleErrorBody](amazon_network_firewall/errors/describe_proxy_rule_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_network_firewall/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_network_firewall/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_proxy_rule(x_amz_target: XAmzTargetUpdateProxyRuleOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateProxyRuleErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the properties of the specified proxy rule.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.proxy_rule_api.with_raw_response.update_proxy_rule(
    XAmzTargetUpdateProxyRule.NETWORK_FIREWALL_20201112_UPDATE_PROXY_RULE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateProxyRuleErrorBody
```

**Async**

```python
result = await async_client.proxy_rule_api.with_raw_response.update_proxy_rule(
    XAmzTargetUpdateProxyRule.NETWORK_FIREWALL_20201112_UPDATE_PROXY_RULE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateProxyRuleErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateProxyRuleOrStr](amazon_network_firewall/models/enums/x_amz_target_update_proxy_rule.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_network_firewall/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_network_firewall/core/results.py)&#91;None, [UpdateProxyRuleErrorBody](amazon_network_firewall/errors/update_proxy_rule_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateProxyRuleErrorBody](amazon_network_firewall/errors/update_proxy_rule_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_network_firewall/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_network_firewall/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## ProxyRuleGroupApi

> Source: [ProxyRuleGroupApi](amazon_network_firewall/apis/proxy_rule_group_api.py)

<details>
<summary><code>def create_proxy_rule_group(x_amz_target: XAmzTargetAwsNetworkFirewallProxyRuleGroupApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateProxyRuleGroupErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates an Network Firewall ProxyRuleGroup Collections of related proxy filtering rules. Rule groups help you manage and reuse sets of rules across multiple proxy configurations. To manage a proxy rule group's tags, use the standard Amazon Web Services resource tagging operations, ListTagsForResource, TagResource, and UntagResource. To retrieve information about proxy rule groups, use ListProxyRuleGroups and DescribeProxyRuleGroup. To retrieve information about individual proxy rules, use DescribeProxyRuleGroup and DescribeProxyRule.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.proxy_rule_group_api.with_raw_response.create_proxy_rule_group(
    XAmzTargetAwsNetworkFirewallProxyRuleGroupApi.NETWORK_FIREWALL_20201112_CREATE_PROXY_RULE_GROUP
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateProxyRuleGroupErrorBody
```

**Async**

```python
result = await async_client.proxy_rule_group_api.with_raw_response.create_proxy_rule_group(
    XAmzTargetAwsNetworkFirewallProxyRuleGroupApi.NETWORK_FIREWALL_20201112_CREATE_PROXY_RULE_GROUP
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateProxyRuleGroupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAwsNetworkFirewallProxyRuleGroupApiOrStr](amazon_network_firewall/models/enums/x_amz_target_aws_network_firewall_proxy_rule_group_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_network_firewall/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_network_firewall/core/results.py)&#91;None, [CreateProxyRuleGroupErrorBody](amazon_network_firewall/errors/create_proxy_rule_group_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateProxyRuleGroupErrorBody](amazon_network_firewall/errors/create_proxy_rule_group_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_network_firewall/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_network_firewall/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_proxy_rule_group(x_amz_target: XAmzTargetDeleteProxyRuleGroupOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteProxyRuleGroupErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the specified ProxyRuleGroup.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.proxy_rule_group_api.with_raw_response.delete_proxy_rule_group(
    XAmzTargetDeleteProxyRuleGroup.NETWORK_FIREWALL_20201112_DELETE_PROXY_RULE_GROUP
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteProxyRuleGroupErrorBody
```

**Async**

```python
result = await async_client.proxy_rule_group_api.with_raw_response.delete_proxy_rule_group(
    XAmzTargetDeleteProxyRuleGroup.NETWORK_FIREWALL_20201112_DELETE_PROXY_RULE_GROUP
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteProxyRuleGroupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteProxyRuleGroupOrStr](amazon_network_firewall/models/enums/x_amz_target_delete_proxy_rule_group.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_network_firewall/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_network_firewall/core/results.py)&#91;None, [DeleteProxyRuleGroupErrorBody](amazon_network_firewall/errors/delete_proxy_rule_group_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteProxyRuleGroupErrorBody](amazon_network_firewall/errors/delete_proxy_rule_group_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_network_firewall/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_network_firewall/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_proxy_rule_group(x_amz_target: XAmzTargetDescribeProxyRuleGroupOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeProxyRuleGroupErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the data objects for the specified proxy rule group.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.proxy_rule_group_api.with_raw_response.describe_proxy_rule_group(
    XAmzTargetDescribeProxyRuleGroup.NETWORK_FIREWALL_20201112_DESCRIBE_PROXY_RULE_GROUP
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeProxyRuleGroupErrorBody
```

**Async**

```python
result = await async_client.proxy_rule_group_api.with_raw_response.describe_proxy_rule_group(
    XAmzTargetDescribeProxyRuleGroup.NETWORK_FIREWALL_20201112_DESCRIBE_PROXY_RULE_GROUP
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeProxyRuleGroupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeProxyRuleGroupOrStr](amazon_network_firewall/models/enums/x_amz_target_describe_proxy_rule_group.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_network_firewall/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_network_firewall/core/results.py)&#91;None, [DescribeProxyRuleGroupErrorBody](amazon_network_firewall/errors/describe_proxy_rule_group_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeProxyRuleGroupErrorBody](amazon_network_firewall/errors/describe_proxy_rule_group_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_network_firewall/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_network_firewall/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_proxy_rule_groups(x_amz_target: XAmzTargetListProxyRuleGroupsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListProxyRuleGroupsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves the metadata for the proxy rule groups that you have defined. Depending on your setting for max results and the number of proxy rule groups, a single call might not return the full list.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.proxy_rule_group_api.with_raw_response.list_proxy_rule_groups(
    XAmzTargetListProxyRuleGroups.NETWORK_FIREWALL_20201112_LIST_PROXY_RULE_GROUPS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListProxyRuleGroupsErrorBody
```

**Async**

```python
result = await async_client.proxy_rule_group_api.with_raw_response.list_proxy_rule_groups(
    XAmzTargetListProxyRuleGroups.NETWORK_FIREWALL_20201112_LIST_PROXY_RULE_GROUPS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListProxyRuleGroupsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListProxyRuleGroupsOrStr](amazon_network_firewall/models/enums/x_amz_target_list_proxy_rule_groups.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_network_firewall/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_network_firewall/core/results.py)&#91;None, [ListProxyRuleGroupsErrorBody](amazon_network_firewall/errors/list_proxy_rule_groups_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListProxyRuleGroupsErrorBody](amazon_network_firewall/errors/list_proxy_rule_groups_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_network_firewall/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_network_firewall/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## VpcEndpointAssociationApi

> Source: [VpcEndpointAssociationApi](amazon_network_firewall/apis/vpc_endpoint_association_api.py)

<details>
<summary><code>def create_vpc_endpoint_association(x_amz_target: XAmzTargetAwsNetworkFirewallVpcEndpointAssociationApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateVpcEndpointAssociationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a firewall endpoint for an Network Firewall firewall. This type of firewall endpoint is independent of the firewall endpoints that you specify in the Firewall itself, and you define it in addition to those endpoints after the firewall has been created. You can define a VPC endpoint association using a different VPC than the one you used in the firewall specifications.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.vpc_endpoint_association_api.with_raw_response.create_vpc_endpoint_association(
    XAmzTargetAwsNetworkFirewallVpcEndpointAssociationApi.NETWORK_FIREWALL_20201112_CREATE_VPC_ENDPOINT_ASSOCIATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateVpcEndpointAssociationErrorBody
```

**Async**

```python
result = await async_client.vpc_endpoint_association_api.with_raw_response.create_vpc_endpoint_association(
    XAmzTargetAwsNetworkFirewallVpcEndpointAssociationApi.NETWORK_FIREWALL_20201112_CREATE_VPC_ENDPOINT_ASSOCIATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateVpcEndpointAssociationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAwsNetworkFirewallVpcEndpointAssociationApiOrStr](amazon_network_firewall/models/enums/x_amz_target_aws_network_firewall_vpc_endpoint_association_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_network_firewall/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_network_firewall/core/results.py)&#91;None, [CreateVpcEndpointAssociationErrorBody](amazon_network_firewall/errors/create_vpc_endpoint_association_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateVpcEndpointAssociationErrorBody](amazon_network_firewall/errors/create_vpc_endpoint_association_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_network_firewall/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_network_firewall/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_vpc_endpoint_association(x_amz_target: XAmzTargetDeleteVpcEndpointAssociationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteVpcEndpointAssociationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the specified VpcEndpointAssociation. You can check whether an endpoint association is in use by reviewing the route tables for the Availability Zones where you have the endpoint subnet mapping. You can retrieve the subnet mapping by calling DescribeVpcEndpointAssociation. You define and update the route tables through Amazon VPC. As needed, update the route tables for the Availability Zone to remove the firewall endpoint for the association. When the route tables no longer use the firewall endpoint, you can remove the endpoint association safely.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.vpc_endpoint_association_api.with_raw_response.delete_vpc_endpoint_association(
    XAmzTargetDeleteVpcEndpointAssociation.NETWORK_FIREWALL_20201112_DELETE_VPC_ENDPOINT_ASSOCIATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteVpcEndpointAssociationErrorBody
```

**Async**

```python
result = await async_client.vpc_endpoint_association_api.with_raw_response.delete_vpc_endpoint_association(
    XAmzTargetDeleteVpcEndpointAssociation.NETWORK_FIREWALL_20201112_DELETE_VPC_ENDPOINT_ASSOCIATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteVpcEndpointAssociationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteVpcEndpointAssociationOrStr](amazon_network_firewall/models/enums/x_amz_target_delete_vpc_endpoint_association.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_network_firewall/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_network_firewall/core/results.py)&#91;None, [DeleteVpcEndpointAssociationErrorBody](amazon_network_firewall/errors/delete_vpc_endpoint_association_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteVpcEndpointAssociationErrorBody](amazon_network_firewall/errors/delete_vpc_endpoint_association_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_network_firewall/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_network_firewall/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_vpc_endpoint_association(x_amz_target: XAmzTargetDescribeVpcEndpointAssociationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeVpcEndpointAssociationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the data object for the specified VPC endpoint association.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.vpc_endpoint_association_api.with_raw_response.describe_vpc_endpoint_association(
    XAmzTargetDescribeVpcEndpointAssociation.NETWORK_FIREWALL_20201112_DESCRIBE_VPC_ENDPOINT_ASSOCIATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeVpcEndpointAssociationErrorBody
```

**Async**

```python
result = await async_client.vpc_endpoint_association_api.with_raw_response.describe_vpc_endpoint_association(
    XAmzTargetDescribeVpcEndpointAssociation.NETWORK_FIREWALL_20201112_DESCRIBE_VPC_ENDPOINT_ASSOCIATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeVpcEndpointAssociationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeVpcEndpointAssociationOrStr](amazon_network_firewall/models/enums/x_amz_target_describe_vpc_endpoint_association.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_network_firewall/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_network_firewall/core/results.py)&#91;None, [DescribeVpcEndpointAssociationErrorBody](amazon_network_firewall/errors/describe_vpc_endpoint_association_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeVpcEndpointAssociationErrorBody](amazon_network_firewall/errors/describe_vpc_endpoint_association_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_network_firewall/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_network_firewall/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_vpc_endpoint_associations(x_amz_target: XAmzTargetListVpcEndpointAssociationsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListVpcEndpointAssociationsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves the metadata for the VPC endpoint associations that you have defined. If you specify a fireawll, this returns only the endpoint associations for that firewall. Depending on your setting for max results and the number of associations, a single call might not return the full list.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.vpc_endpoint_association_api.with_raw_response.list_vpc_endpoint_associations(
    XAmzTargetListVpcEndpointAssociations.NETWORK_FIREWALL_20201112_LIST_VPC_ENDPOINT_ASSOCIATIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListVpcEndpointAssociationsErrorBody
```

**Async**

```python
result = await async_client.vpc_endpoint_association_api.with_raw_response.list_vpc_endpoint_associations(
    XAmzTargetListVpcEndpointAssociations.NETWORK_FIREWALL_20201112_LIST_VPC_ENDPOINT_ASSOCIATIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListVpcEndpointAssociationsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListVpcEndpointAssociationsOrStr](amazon_network_firewall/models/enums/x_amz_target_list_vpc_endpoint_associations.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_network_firewall/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_network_firewall/core/results.py)&#91;None, [ListVpcEndpointAssociationsErrorBody](amazon_network_firewall/errors/list_vpc_endpoint_associations_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListVpcEndpointAssociationsErrorBody](amazon_network_firewall/errors/list_vpc_endpoint_associations_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_network_firewall/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_network_firewall/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

