<!-- Generated file — do not edit; regenerated with the SDK. -->

# ProxyConfigurationApi — operations

Accessor: `client.proxy_configuration_api` · Source: `amazon_network_firewall/apis/proxy_configuration_api.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.proxy_configuration_api.create_proxy_configuration

- **Route**: `POST /#CreateProxyConfiguration`
- **Auth**: `sigv4`
- **Signature**: `def create_proxy_configuration(x_amz_target: XAmzTargetAwsNetworkFirewallProxyConfigurationApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateProxyConfigurationErrorBody]`
- **Error**: `CreateProxyConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAwsNetworkFirewallProxyConfigurationApiOrStr` | `amazon_network_firewall/models/enums/x_amz_target_aws_network_firewall_proxy_configuration_api.py` |
| `CreateProxyConfigurationErrorBody` | `amazon_network_firewall/errors/create_proxy_configuration_error.py` |

### client.proxy_configuration_api.delete_proxy_configuration

- **Route**: `POST /#DeleteProxyConfiguration`
- **Auth**: `sigv4`
- **Signature**: `def delete_proxy_configuration(x_amz_target: XAmzTargetDeleteProxyConfigurationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteProxyConfigurationErrorBody]`
- **Error**: `DeleteProxyConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteProxyConfigurationOrStr` | `amazon_network_firewall/models/enums/x_amz_target_delete_proxy_configuration.py` |
| `DeleteProxyConfigurationErrorBody` | `amazon_network_firewall/errors/delete_proxy_configuration_error.py` |

### client.proxy_configuration_api.describe_proxy_configuration

- **Route**: `POST /#DescribeProxyConfiguration`
- **Auth**: `sigv4`
- **Signature**: `def describe_proxy_configuration(x_amz_target: XAmzTargetDescribeProxyConfigurationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeProxyConfigurationErrorBody]`
- **Error**: `DescribeProxyConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeProxyConfigurationOrStr` | `amazon_network_firewall/models/enums/x_amz_target_describe_proxy_configuration.py` |
| `DescribeProxyConfigurationErrorBody` | `amazon_network_firewall/errors/describe_proxy_configuration_error.py` |

### client.proxy_configuration_api.list_proxy_configurations

- **Route**: `POST /#ListProxyConfigurations`
- **Auth**: `sigv4`
- **Signature**: `def list_proxy_configurations(x_amz_target: XAmzTargetListProxyConfigurationsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListProxyConfigurationsErrorBody]`
- **Error**: `ListProxyConfigurationsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListProxyConfigurationsOrStr` | `amazon_network_firewall/models/enums/x_amz_target_list_proxy_configurations.py` |
| `ListProxyConfigurationsErrorBody` | `amazon_network_firewall/errors/list_proxy_configurations_error.py` |

### client.proxy_configuration_api.update_proxy_configuration

- **Route**: `POST /#UpdateProxyConfiguration`
- **Auth**: `sigv4`
- **Signature**: `def update_proxy_configuration(x_amz_target: XAmzTargetUpdateProxyConfigurationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateProxyConfigurationErrorBody]`
- **Error**: `UpdateProxyConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateProxyConfigurationOrStr` | `amazon_network_firewall/models/enums/x_amz_target_update_proxy_configuration.py` |
| `UpdateProxyConfigurationErrorBody` | `amazon_network_firewall/errors/update_proxy_configuration_error.py` |

