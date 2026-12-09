<!-- Generated file — do not edit; regenerated with the SDK. -->

# ProxyApi — operations

Accessor: `client.proxy_api` · Source: `amazon_network_firewall/apis/proxy_api.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.proxy_api.create_proxy

- **Route**: `POST /#CreateProxy`
- **Auth**: `sigv4`
- **Signature**: `def create_proxy(x_amz_target: XAmzTargetAwsNetworkFirewallProxyApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateProxyErrorBody]`
- **Error**: `CreateProxyErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAwsNetworkFirewallProxyApiOrStr` | `amazon_network_firewall/models/enums/x_amz_target_aws_network_firewall_proxy_api.py` |
| `CreateProxyErrorBody` | `amazon_network_firewall/errors/create_proxy_error.py` |

### client.proxy_api.delete_proxy

- **Route**: `POST /#DeleteProxy`
- **Auth**: `sigv4`
- **Signature**: `def delete_proxy(x_amz_target: XAmzTargetDeleteProxyOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteProxyErrorBody]`
- **Error**: `DeleteProxyErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteProxyOrStr` | `amazon_network_firewall/models/enums/x_amz_target_delete_proxy.py` |
| `DeleteProxyErrorBody` | `amazon_network_firewall/errors/delete_proxy_error.py` |

### client.proxy_api.describe_proxy

- **Route**: `POST /#DescribeProxy`
- **Auth**: `sigv4`
- **Signature**: `def describe_proxy(x_amz_target: XAmzTargetDescribeProxyOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeProxyErrorBody]`
- **Error**: `DescribeProxyErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeProxyOrStr` | `amazon_network_firewall/models/enums/x_amz_target_describe_proxy.py` |
| `DescribeProxyErrorBody` | `amazon_network_firewall/errors/describe_proxy_error.py` |

### client.proxy_api.list_proxies

- **Route**: `POST /#ListProxies`
- **Auth**: `sigv4`
- **Signature**: `def list_proxies(x_amz_target: XAmzTargetListProxiesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListProxiesErrorBody]`
- **Error**: `ListProxiesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListProxiesOrStr` | `amazon_network_firewall/models/enums/x_amz_target_list_proxies.py` |
| `ListProxiesErrorBody` | `amazon_network_firewall/errors/list_proxies_error.py` |

### client.proxy_api.update_proxy

- **Route**: `POST /#UpdateProxy`
- **Auth**: `sigv4`
- **Signature**: `def update_proxy(x_amz_target: XAmzTargetUpdateProxyOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateProxyErrorBody]`
- **Error**: `UpdateProxyErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateProxyOrStr` | `amazon_network_firewall/models/enums/x_amz_target_update_proxy.py` |
| `UpdateProxyErrorBody` | `amazon_network_firewall/errors/update_proxy_error.py` |

