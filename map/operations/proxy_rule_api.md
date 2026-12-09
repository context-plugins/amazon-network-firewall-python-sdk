<!-- Generated file — do not edit; regenerated with the SDK. -->

# ProxyRuleApi — operations

Accessor: `client.proxy_rule_api` · Source: `amazon_network_firewall/apis/proxy_rule_api.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.proxy_rule_api.create_proxy_rules

- **Route**: `POST /#CreateProxyRules`
- **Auth**: `sigv4`
- **Signature**: `def create_proxy_rules(x_amz_target: XAmzTargetAwsNetworkFirewallProxyRuleApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateProxyRulesErrorBody]`
- **Error**: `CreateProxyRulesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAwsNetworkFirewallProxyRuleApiOrStr` | `amazon_network_firewall/models/enums/x_amz_target_aws_network_firewall_proxy_rule_api.py` |
| `CreateProxyRulesErrorBody` | `amazon_network_firewall/errors/create_proxy_rules_error.py` |

### client.proxy_rule_api.delete_proxy_rules

- **Route**: `POST /#DeleteProxyRules`
- **Auth**: `sigv4`
- **Signature**: `def delete_proxy_rules(x_amz_target: XAmzTargetDeleteProxyRulesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteProxyRulesErrorBody]`
- **Error**: `DeleteProxyRulesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteProxyRulesOrStr` | `amazon_network_firewall/models/enums/x_amz_target_delete_proxy_rules.py` |
| `DeleteProxyRulesErrorBody` | `amazon_network_firewall/errors/delete_proxy_rules_error.py` |

### client.proxy_rule_api.describe_proxy_rule

- **Route**: `POST /#DescribeProxyRule`
- **Auth**: `sigv4`
- **Signature**: `def describe_proxy_rule(x_amz_target: XAmzTargetDescribeProxyRuleOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeProxyRuleErrorBody]`
- **Error**: `DescribeProxyRuleErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeProxyRuleOrStr` | `amazon_network_firewall/models/enums/x_amz_target_describe_proxy_rule.py` |
| `DescribeProxyRuleErrorBody` | `amazon_network_firewall/errors/describe_proxy_rule_error.py` |

### client.proxy_rule_api.update_proxy_rule

- **Route**: `POST /#UpdateProxyRule`
- **Auth**: `sigv4`
- **Signature**: `def update_proxy_rule(x_amz_target: XAmzTargetUpdateProxyRuleOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateProxyRuleErrorBody]`
- **Error**: `UpdateProxyRuleErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateProxyRuleOrStr` | `amazon_network_firewall/models/enums/x_amz_target_update_proxy_rule.py` |
| `UpdateProxyRuleErrorBody` | `amazon_network_firewall/errors/update_proxy_rule_error.py` |

