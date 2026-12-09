<!-- Generated file — do not edit; regenerated with the SDK. -->

# FirewallPolicyV2Api — operations

Accessor: `client.firewall_policy_v2_api` · Source: `amazon_network_firewall/apis/firewall_policy_v2_api.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.firewall_policy_v2_api.create_firewall_policy_v2

- **Route**: `POST /#CreateFirewallPolicyV2`
- **Auth**: `sigv4`
- **Signature**: `def create_firewall_policy_v2(x_amz_target: XAmzTargetAwsNetworkFirewallFirewallPolicyV2ApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateFirewallPolicyV2ErrorBody]`
- **Error**: `CreateFirewallPolicyV2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAwsNetworkFirewallFirewallPolicyV2ApiOrStr` | `amazon_network_firewall/models/enums/x_amz_target_aws_network_firewall_firewall_policy_v2_api.py` |
| `CreateFirewallPolicyV2ErrorBody` | `amazon_network_firewall/errors/create_firewall_policy_v2_error.py` |

### client.firewall_policy_v2_api.delete_firewall_policy_v2

- **Route**: `POST /#DeleteFirewallPolicyV2`
- **Auth**: `sigv4`
- **Signature**: `def delete_firewall_policy_v2(x_amz_target: XAmzTargetDeleteFirewallPolicyV2OrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteFirewallPolicyV2ErrorBody]`
- **Error**: `DeleteFirewallPolicyV2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteFirewallPolicyV2OrStr` | `amazon_network_firewall/models/enums/x_amz_target_delete_firewall_policy_v2.py` |
| `DeleteFirewallPolicyV2ErrorBody` | `amazon_network_firewall/errors/delete_firewall_policy_v2_error.py` |

### client.firewall_policy_v2_api.describe_firewall_policy_v2

- **Route**: `POST /#DescribeFirewallPolicyV2`
- **Auth**: `sigv4`
- **Signature**: `def describe_firewall_policy_v2(x_amz_target: XAmzTargetDescribeFirewallPolicyV2OrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeFirewallPolicyV2ErrorBody]`
- **Error**: `DescribeFirewallPolicyV2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeFirewallPolicyV2OrStr` | `amazon_network_firewall/models/enums/x_amz_target_describe_firewall_policy_v2.py` |
| `DescribeFirewallPolicyV2ErrorBody` | `amazon_network_firewall/errors/describe_firewall_policy_v2_error.py` |

### client.firewall_policy_v2_api.update_firewall_policy_v2

- **Route**: `POST /#UpdateFirewallPolicyV2`
- **Auth**: `sigv4`
- **Signature**: `def update_firewall_policy_v2(x_amz_target: XAmzTargetUpdateFirewallPolicyV2OrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateFirewallPolicyV2ErrorBody]`
- **Error**: `UpdateFirewallPolicyV2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateFirewallPolicyV2OrStr` | `amazon_network_firewall/models/enums/x_amz_target_update_firewall_policy_v2.py` |
| `UpdateFirewallPolicyV2ErrorBody` | `amazon_network_firewall/errors/update_firewall_policy_v2_error.py` |

