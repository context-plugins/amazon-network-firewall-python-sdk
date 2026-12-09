<!-- Generated file — do not edit; regenerated with the SDK. -->

# NetworkFirewallTransitGatewayAttachment — operations

Accessor: `client.network_firewall_transit_gateway_attachment` · Source: `amazon_network_firewall/apis/network_firewall_transit_gateway_attachment.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.network_firewall_transit_gateway_attachment.accept_network_firewall_transit_gateway_attachment

- **Route**: `POST /#AcceptNetworkFirewallTransitGatewayAttachment`
- **Auth**: `sigv4`
- **Signature**: `def accept_network_firewall_transit_gateway_attachment(x_amz_target: XAmzTargetAwsNetworkFirewallNetworkFirewallTransitGatewayAttachmentApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, AcceptNetworkFirewallTransitGatewayAttachmentErrorBody]`
- **Error**: `AcceptNetworkFirewallTransitGatewayAttachmentErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAwsNetworkFirewallNetworkFirewallTransitGatewayAttachmentApiOrStr` | `amazon_network_firewall/models/enums/x_amz_target_aws_network_firewall_network_firewall_transit_gateway_attachment_api.py` |
| `AcceptNetworkFirewallTransitGatewayAttachmentErrorBody` | `amazon_network_firewall/errors/accept_network_firewall_transit_gateway_attachment_error.py` |

### client.network_firewall_transit_gateway_attachment.delete_network_firewall_transit_gateway_attachment

- **Route**: `POST /#DeleteNetworkFirewallTransitGatewayAttachment`
- **Auth**: `sigv4`
- **Signature**: `def delete_network_firewall_transit_gateway_attachment(x_amz_target: XAmzTargetDeleteNetworkFirewallTransitGatewayAttachmentOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteNetworkFirewallTransitGatewayAttachmentErrorBody]`
- **Error**: `DeleteNetworkFirewallTransitGatewayAttachmentErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteNetworkFirewallTransitGatewayAttachmentOrStr` | `amazon_network_firewall/models/enums/x_amz_target_delete_network_firewall_transit_gateway_attachment.py` |
| `DeleteNetworkFirewallTransitGatewayAttachmentErrorBody` | `amazon_network_firewall/errors/delete_network_firewall_transit_gateway_attachment_error.py` |

### client.network_firewall_transit_gateway_attachment.reject_network_firewall_transit_gateway_attachment

- **Route**: `POST /#RejectNetworkFirewallTransitGatewayAttachment`
- **Auth**: `sigv4`
- **Signature**: `def reject_network_firewall_transit_gateway_attachment(x_amz_target: XAmzTargetRejectNetworkFirewallTransitGatewayAttachmentOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RejectNetworkFirewallTransitGatewayAttachmentErrorBody]`
- **Error**: `RejectNetworkFirewallTransitGatewayAttachmentErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetRejectNetworkFirewallTransitGatewayAttachmentOrStr` | `amazon_network_firewall/models/enums/x_amz_target_reject_network_firewall_transit_gateway_attachment.py` |
| `RejectNetworkFirewallTransitGatewayAttachmentErrorBody` | `amazon_network_firewall/errors/reject_network_firewall_transit_gateway_attachment_error.py` |

