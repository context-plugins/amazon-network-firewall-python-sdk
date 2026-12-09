<!-- Generated file — do not edit; regenerated with the SDK. -->

# VpcEndpointAssociationApi — operations

Accessor: `client.vpc_endpoint_association_api` · Source: `amazon_network_firewall/apis/vpc_endpoint_association_api.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.vpc_endpoint_association_api.create_vpc_endpoint_association

- **Route**: `POST /#CreateVpcEndpointAssociation`
- **Auth**: `sigv4`
- **Signature**: `def create_vpc_endpoint_association(x_amz_target: XAmzTargetAwsNetworkFirewallVpcEndpointAssociationApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateVpcEndpointAssociationErrorBody]`
- **Error**: `CreateVpcEndpointAssociationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAwsNetworkFirewallVpcEndpointAssociationApiOrStr` | `amazon_network_firewall/models/enums/x_amz_target_aws_network_firewall_vpc_endpoint_association_api.py` |
| `CreateVpcEndpointAssociationErrorBody` | `amazon_network_firewall/errors/create_vpc_endpoint_association_error.py` |

### client.vpc_endpoint_association_api.delete_vpc_endpoint_association

- **Route**: `POST /#DeleteVpcEndpointAssociation`
- **Auth**: `sigv4`
- **Signature**: `def delete_vpc_endpoint_association(x_amz_target: XAmzTargetDeleteVpcEndpointAssociationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteVpcEndpointAssociationErrorBody]`
- **Error**: `DeleteVpcEndpointAssociationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteVpcEndpointAssociationOrStr` | `amazon_network_firewall/models/enums/x_amz_target_delete_vpc_endpoint_association.py` |
| `DeleteVpcEndpointAssociationErrorBody` | `amazon_network_firewall/errors/delete_vpc_endpoint_association_error.py` |

### client.vpc_endpoint_association_api.describe_vpc_endpoint_association

- **Route**: `POST /#DescribeVpcEndpointAssociation`
- **Auth**: `sigv4`
- **Signature**: `def describe_vpc_endpoint_association(x_amz_target: XAmzTargetDescribeVpcEndpointAssociationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeVpcEndpointAssociationErrorBody]`
- **Error**: `DescribeVpcEndpointAssociationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeVpcEndpointAssociationOrStr` | `amazon_network_firewall/models/enums/x_amz_target_describe_vpc_endpoint_association.py` |
| `DescribeVpcEndpointAssociationErrorBody` | `amazon_network_firewall/errors/describe_vpc_endpoint_association_error.py` |

### client.vpc_endpoint_association_api.list_vpc_endpoint_associations

- **Route**: `POST /#ListVpcEndpointAssociations`
- **Auth**: `sigv4`
- **Signature**: `def list_vpc_endpoint_associations(x_amz_target: XAmzTargetListVpcEndpointAssociationsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListVpcEndpointAssociationsErrorBody]`
- **Error**: `ListVpcEndpointAssociationsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListVpcEndpointAssociationsOrStr` | `amazon_network_firewall/models/enums/x_amz_target_list_vpc_endpoint_associations.py` |
| `ListVpcEndpointAssociationsErrorBody` | `amazon_network_firewall/errors/list_vpc_endpoint_associations_error.py` |

