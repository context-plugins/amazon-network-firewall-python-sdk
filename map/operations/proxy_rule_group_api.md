<!-- Generated file — do not edit; regenerated with the SDK. -->

# ProxyRuleGroupApi — operations

Accessor: `client.proxy_rule_group_api` · Source: `amazon_network_firewall/apis/proxy_rule_group_api.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.proxy_rule_group_api.create_proxy_rule_group

- **Route**: `POST /#CreateProxyRuleGroup`
- **Auth**: `sigv4`
- **Signature**: `def create_proxy_rule_group(x_amz_target: XAmzTargetAwsNetworkFirewallProxyRuleGroupApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateProxyRuleGroupErrorBody]`
- **Error**: `CreateProxyRuleGroupErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAwsNetworkFirewallProxyRuleGroupApiOrStr` | `amazon_network_firewall/models/enums/x_amz_target_aws_network_firewall_proxy_rule_group_api.py` |
| `CreateProxyRuleGroupErrorBody` | `amazon_network_firewall/errors/create_proxy_rule_group_error.py` |

### client.proxy_rule_group_api.delete_proxy_rule_group

- **Route**: `POST /#DeleteProxyRuleGroup`
- **Auth**: `sigv4`
- **Signature**: `def delete_proxy_rule_group(x_amz_target: XAmzTargetDeleteProxyRuleGroupOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteProxyRuleGroupErrorBody]`
- **Error**: `DeleteProxyRuleGroupErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteProxyRuleGroupOrStr` | `amazon_network_firewall/models/enums/x_amz_target_delete_proxy_rule_group.py` |
| `DeleteProxyRuleGroupErrorBody` | `amazon_network_firewall/errors/delete_proxy_rule_group_error.py` |

### client.proxy_rule_group_api.describe_proxy_rule_group

- **Route**: `POST /#DescribeProxyRuleGroup`
- **Auth**: `sigv4`
- **Signature**: `def describe_proxy_rule_group(x_amz_target: XAmzTargetDescribeProxyRuleGroupOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeProxyRuleGroupErrorBody]`
- **Error**: `DescribeProxyRuleGroupErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeProxyRuleGroupOrStr` | `amazon_network_firewall/models/enums/x_amz_target_describe_proxy_rule_group.py` |
| `DescribeProxyRuleGroupErrorBody` | `amazon_network_firewall/errors/describe_proxy_rule_group_error.py` |

### client.proxy_rule_group_api.list_proxy_rule_groups

- **Route**: `POST /#ListProxyRuleGroups`
- **Auth**: `sigv4`
- **Signature**: `def list_proxy_rule_groups(x_amz_target: XAmzTargetListProxyRuleGroupsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListProxyRuleGroupsErrorBody]`
- **Error**: `ListProxyRuleGroupsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListProxyRuleGroupsOrStr` | `amazon_network_firewall/models/enums/x_amz_target_list_proxy_rule_groups.py` |
| `ListProxyRuleGroupsErrorBody` | `amazon_network_firewall/errors/list_proxy_rule_groups_error.py` |

