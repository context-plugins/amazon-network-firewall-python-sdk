<!-- Generated file — do not edit; regenerated with the SDK. -->

# ContainerAssociation — operations

Accessor: `client.container_association` · Source: `amazon_network_firewall/apis/container_association.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.container_association.create_container_association

- **Route**: `POST /#CreateContainerAssociation`
- **Auth**: `sigv4`
- **Signature**: `def create_container_association(x_amz_target: XAmzTargetAwsNetworkFirewallContainerAssociationApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateContainerAssociationErrorBody]`
- **Error**: `CreateContainerAssociationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAwsNetworkFirewallContainerAssociationApiOrStr` | `amazon_network_firewall/models/enums/x_amz_target_aws_network_firewall_container_association_api.py` |
| `CreateContainerAssociationErrorBody` | `amazon_network_firewall/errors/create_container_association_error.py` |

### client.container_association.delete_container_association

- **Route**: `POST /#DeleteContainerAssociation`
- **Auth**: `sigv4`
- **Signature**: `def delete_container_association(x_amz_target: XAmzTargetDeleteContainerAssociationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteContainerAssociationErrorBody]`
- **Error**: `DeleteContainerAssociationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteContainerAssociationOrStr` | `amazon_network_firewall/models/enums/x_amz_target_delete_container_association.py` |
| `DeleteContainerAssociationErrorBody` | `amazon_network_firewall/errors/delete_container_association_error.py` |

### client.container_association.describe_container_association

- **Route**: `POST /#DescribeContainerAssociation`
- **Auth**: `sigv4`
- **Signature**: `def describe_container_association(x_amz_target: XAmzTargetDescribeContainerAssociationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeContainerAssociationErrorBody]`
- **Error**: `DescribeContainerAssociationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeContainerAssociationOrStr` | `amazon_network_firewall/models/enums/x_amz_target_describe_container_association.py` |
| `DescribeContainerAssociationErrorBody` | `amazon_network_firewall/errors/describe_container_association_error.py` |

### client.container_association.list_container_associations

- **Route**: `POST /#ListContainerAssociations`
- **Auth**: `sigv4`
- **Signature**: `def list_container_associations(x_amz_target: XAmzTargetListContainerAssociationsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListContainerAssociationsErrorBody]`
- **Error**: `ListContainerAssociationsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListContainerAssociationsOrStr` | `amazon_network_firewall/models/enums/x_amz_target_list_container_associations.py` |
| `ListContainerAssociationsErrorBody` | `amazon_network_firewall/errors/list_container_associations_error.py` |

### client.container_association.update_container_association

- **Route**: `POST /#UpdateContainerAssociation`
- **Auth**: `sigv4`
- **Signature**: `def update_container_association(x_amz_target: XAmzTargetUpdateContainerAssociationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateContainerAssociationErrorBody]`
- **Error**: `UpdateContainerAssociationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateContainerAssociationOrStr` | `amazon_network_firewall/models/enums/x_amz_target_update_container_association.py` |
| `UpdateContainerAssociationErrorBody` | `amazon_network_firewall/errors/update_container_association_error.py` |

