<!-- Generated file — do not edit; regenerated with the SDK. -->

# AwsNetworkFirewall — operations

Accessor: `client.aws_network_firewall` · Source: `amazon_network_firewall/apis/aws_network_firewall.py` · 36 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.aws_network_firewall.associate_firewall_policy

- **Route**: `POST /#AssociateFirewallPolicy`
- **Auth**: `sigv4`
- **Signature**: `def associate_firewall_policy(x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, AssociateFirewallPolicyErrorBody]`
- **Error**: `AssociateFirewallPolicyErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetOrStr` | `amazon_network_firewall/models/enums/x_amz_target.py` |
| `AssociateFirewallPolicyErrorBody` | `amazon_network_firewall/errors/associate_firewall_policy_error.py` |

### client.aws_network_firewall.associate_subnets

- **Route**: `POST /#AssociateSubnets`
- **Auth**: `sigv4`
- **Signature**: `def associate_subnets(x_amz_target: XAmzTargetAssociateSubnetsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, AssociateSubnetsErrorBody]`
- **Error**: `AssociateSubnetsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAssociateSubnetsOrStr` | `amazon_network_firewall/models/enums/x_amz_target_associate_subnets.py` |
| `AssociateSubnetsErrorBody` | `amazon_network_firewall/errors/associate_subnets_error.py` |

### client.aws_network_firewall.create_firewall

- **Route**: `POST /#CreateFirewall`
- **Auth**: `sigv4`
- **Signature**: `def create_firewall(x_amz_target: XAmzTargetCreateFirewallOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateFirewallErrorBody]`
- **Error**: `CreateFirewallErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetCreateFirewallOrStr` | `amazon_network_firewall/models/enums/x_amz_target_create_firewall.py` |
| `CreateFirewallErrorBody` | `amazon_network_firewall/errors/create_firewall_error.py` |

### client.aws_network_firewall.create_firewall_policy

- **Route**: `POST /#CreateFirewallPolicy`
- **Auth**: `sigv4`
- **Signature**: `def create_firewall_policy(x_amz_target: XAmzTargetCreateFirewallPolicyOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateFirewallPolicyErrorBody]`
- **Error**: `CreateFirewallPolicyErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetCreateFirewallPolicyOrStr` | `amazon_network_firewall/models/enums/x_amz_target_create_firewall_policy.py` |
| `CreateFirewallPolicyErrorBody` | `amazon_network_firewall/errors/create_firewall_policy_error.py` |

### client.aws_network_firewall.create_rule_group

- **Route**: `POST /#CreateRuleGroup`
- **Auth**: `sigv4`
- **Signature**: `def create_rule_group(x_amz_target: XAmzTargetCreateRuleGroupOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateRuleGroupErrorBody]`
- **Error**: `CreateRuleGroupErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetCreateRuleGroupOrStr` | `amazon_network_firewall/models/enums/x_amz_target_create_rule_group.py` |
| `CreateRuleGroupErrorBody` | `amazon_network_firewall/errors/create_rule_group_error.py` |

### client.aws_network_firewall.create_tls_inspection_configuration

- **Route**: `POST /#CreateTLSInspectionConfiguration`
- **Auth**: `sigv4`
- **Signature**: `def create_tls_inspection_configuration(x_amz_target: XAmzTargetCreateTlsInspectionConfigurationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateTlsInspectionConfigurationErrorBody]`
- **Error**: `CreateTlsInspectionConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetCreateTlsInspectionConfigurationOrStr` | `amazon_network_firewall/models/enums/x_amz_target_create_tls_inspection_configuration.py` |
| `CreateTlsInspectionConfigurationErrorBody` | `amazon_network_firewall/errors/create_tls_inspection_configuration_error.py` |

### client.aws_network_firewall.delete_firewall

- **Route**: `POST /#DeleteFirewall`
- **Auth**: `sigv4`
- **Signature**: `def delete_firewall(x_amz_target: XAmzTargetDeleteFirewallOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteFirewallErrorBody]`
- **Error**: `DeleteFirewallErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteFirewallOrStr` | `amazon_network_firewall/models/enums/x_amz_target_delete_firewall.py` |
| `DeleteFirewallErrorBody` | `amazon_network_firewall/errors/delete_firewall_error.py` |

### client.aws_network_firewall.delete_firewall_policy

- **Route**: `POST /#DeleteFirewallPolicy`
- **Auth**: `sigv4`
- **Signature**: `def delete_firewall_policy(x_amz_target: XAmzTargetDeleteFirewallPolicyOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteFirewallPolicyErrorBody]`
- **Error**: `DeleteFirewallPolicyErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteFirewallPolicyOrStr` | `amazon_network_firewall/models/enums/x_amz_target_delete_firewall_policy.py` |
| `DeleteFirewallPolicyErrorBody` | `amazon_network_firewall/errors/delete_firewall_policy_error.py` |

### client.aws_network_firewall.delete_resource_policy

- **Route**: `POST /#DeleteResourcePolicy`
- **Auth**: `sigv4`
- **Signature**: `def delete_resource_policy(x_amz_target: XAmzTargetDeleteResourcePolicyOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteResourcePolicyErrorBody]`
- **Error**: `DeleteResourcePolicyErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteResourcePolicyOrStr` | `amazon_network_firewall/models/enums/x_amz_target_delete_resource_policy.py` |
| `DeleteResourcePolicyErrorBody` | `amazon_network_firewall/errors/delete_resource_policy_error.py` |

### client.aws_network_firewall.delete_rule_group

- **Route**: `POST /#DeleteRuleGroup`
- **Auth**: `sigv4`
- **Signature**: `def delete_rule_group(x_amz_target: XAmzTargetDeleteRuleGroupOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteRuleGroupErrorBody]`
- **Error**: `DeleteRuleGroupErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteRuleGroupOrStr` | `amazon_network_firewall/models/enums/x_amz_target_delete_rule_group.py` |
| `DeleteRuleGroupErrorBody` | `amazon_network_firewall/errors/delete_rule_group_error.py` |

### client.aws_network_firewall.delete_tls_inspection_configuration

- **Route**: `POST /#DeleteTLSInspectionConfiguration`
- **Auth**: `sigv4`
- **Signature**: `def delete_tls_inspection_configuration(x_amz_target: XAmzTargetDeleteTlsInspectionConfigurationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteTlsInspectionConfigurationErrorBody]`
- **Error**: `DeleteTlsInspectionConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteTlsInspectionConfigurationOrStr` | `amazon_network_firewall/models/enums/x_amz_target_delete_tls_inspection_configuration.py` |
| `DeleteTlsInspectionConfigurationErrorBody` | `amazon_network_firewall/errors/delete_tls_inspection_configuration_error.py` |

### client.aws_network_firewall.describe_firewall

- **Route**: `POST /#DescribeFirewall`
- **Auth**: `sigv4`
- **Signature**: `def describe_firewall(x_amz_target: XAmzTargetDescribeFirewallOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeFirewallErrorBody]`
- **Error**: `DescribeFirewallErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeFirewallOrStr` | `amazon_network_firewall/models/enums/x_amz_target_describe_firewall.py` |
| `DescribeFirewallErrorBody` | `amazon_network_firewall/errors/describe_firewall_error.py` |

### client.aws_network_firewall.describe_firewall_policy

- **Route**: `POST /#DescribeFirewallPolicy`
- **Auth**: `sigv4`
- **Signature**: `def describe_firewall_policy(x_amz_target: XAmzTargetDescribeFirewallPolicyOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeFirewallPolicyErrorBody]`
- **Error**: `DescribeFirewallPolicyErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeFirewallPolicyOrStr` | `amazon_network_firewall/models/enums/x_amz_target_describe_firewall_policy.py` |
| `DescribeFirewallPolicyErrorBody` | `amazon_network_firewall/errors/describe_firewall_policy_error.py` |

### client.aws_network_firewall.describe_logging_configuration

- **Route**: `POST /#DescribeLoggingConfiguration`
- **Auth**: `sigv4`
- **Signature**: `def describe_logging_configuration(x_amz_target: XAmzTargetDescribeLoggingConfigurationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeLoggingConfigurationErrorBody]`
- **Error**: `DescribeLoggingConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeLoggingConfigurationOrStr` | `amazon_network_firewall/models/enums/x_amz_target_describe_logging_configuration.py` |
| `DescribeLoggingConfigurationErrorBody` | `amazon_network_firewall/errors/describe_logging_configuration_error.py` |

### client.aws_network_firewall.describe_resource_policy

- **Route**: `POST /#DescribeResourcePolicy`
- **Auth**: `sigv4`
- **Signature**: `def describe_resource_policy(x_amz_target: XAmzTargetDescribeResourcePolicyOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeResourcePolicyErrorBody]`
- **Error**: `DescribeResourcePolicyErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeResourcePolicyOrStr` | `amazon_network_firewall/models/enums/x_amz_target_describe_resource_policy.py` |
| `DescribeResourcePolicyErrorBody` | `amazon_network_firewall/errors/describe_resource_policy_error.py` |

### client.aws_network_firewall.describe_rule_group

- **Route**: `POST /#DescribeRuleGroup`
- **Auth**: `sigv4`
- **Signature**: `def describe_rule_group(x_amz_target: XAmzTargetDescribeRuleGroupOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeRuleGroupErrorBody]`
- **Error**: `DescribeRuleGroupErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeRuleGroupOrStr` | `amazon_network_firewall/models/enums/x_amz_target_describe_rule_group.py` |
| `DescribeRuleGroupErrorBody` | `amazon_network_firewall/errors/describe_rule_group_error.py` |

### client.aws_network_firewall.describe_rule_group_metadata

- **Route**: `POST /#DescribeRuleGroupMetadata`
- **Auth**: `sigv4`
- **Signature**: `def describe_rule_group_metadata(x_amz_target: XAmzTargetDescribeRuleGroupMetadataOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeRuleGroupMetadataErrorBody]`
- **Error**: `DescribeRuleGroupMetadataErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeRuleGroupMetadataOrStr` | `amazon_network_firewall/models/enums/x_amz_target_describe_rule_group_metadata.py` |
| `DescribeRuleGroupMetadataErrorBody` | `amazon_network_firewall/errors/describe_rule_group_metadata_error.py` |

### client.aws_network_firewall.describe_tls_inspection_configuration

- **Route**: `POST /#DescribeTLSInspectionConfiguration`
- **Auth**: `sigv4`
- **Signature**: `def describe_tls_inspection_configuration(x_amz_target: XAmzTargetDescribeTlsInspectionConfigurationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeTlsInspectionConfigurationErrorBody]`
- **Error**: `DescribeTlsInspectionConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeTlsInspectionConfigurationOrStr` | `amazon_network_firewall/models/enums/x_amz_target_describe_tls_inspection_configuration.py` |
| `DescribeTlsInspectionConfigurationErrorBody` | `amazon_network_firewall/errors/describe_tls_inspection_configuration_error.py` |

### client.aws_network_firewall.disassociate_subnets

- **Route**: `POST /#DisassociateSubnets`
- **Auth**: `sigv4`
- **Signature**: `def disassociate_subnets(x_amz_target: XAmzTargetDisassociateSubnetsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DisassociateSubnetsErrorBody]`
- **Error**: `DisassociateSubnetsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDisassociateSubnetsOrStr` | `amazon_network_firewall/models/enums/x_amz_target_disassociate_subnets.py` |
| `DisassociateSubnetsErrorBody` | `amazon_network_firewall/errors/disassociate_subnets_error.py` |

### client.aws_network_firewall.list_firewall_policies

- **Route**: `POST /#ListFirewallPolicies`
- **Auth**: `sigv4`
- **Signature**: `def list_firewall_policies(x_amz_target: XAmzTargetListFirewallPoliciesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListFirewallPoliciesErrorBody]`
- **Error**: `ListFirewallPoliciesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListFirewallPoliciesOrStr` | `amazon_network_firewall/models/enums/x_amz_target_list_firewall_policies.py` |
| `ListFirewallPoliciesErrorBody` | `amazon_network_firewall/errors/list_firewall_policies_error.py` |

### client.aws_network_firewall.list_firewalls

- **Route**: `POST /#ListFirewalls`
- **Auth**: `sigv4`
- **Signature**: `def list_firewalls(x_amz_target: XAmzTargetListFirewallsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListFirewallsErrorBody]`
- **Error**: `ListFirewallsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListFirewallsOrStr` | `amazon_network_firewall/models/enums/x_amz_target_list_firewalls.py` |
| `ListFirewallsErrorBody` | `amazon_network_firewall/errors/list_firewalls_error.py` |

### client.aws_network_firewall.list_rule_groups

- **Route**: `POST /#ListRuleGroups`
- **Auth**: `sigv4`
- **Signature**: `def list_rule_groups(x_amz_target: XAmzTargetListRuleGroupsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListRuleGroupsErrorBody]`
- **Error**: `ListRuleGroupsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListRuleGroupsOrStr` | `amazon_network_firewall/models/enums/x_amz_target_list_rule_groups.py` |
| `ListRuleGroupsErrorBody` | `amazon_network_firewall/errors/list_rule_groups_error.py` |

### client.aws_network_firewall.list_tls_inspection_configurations

- **Route**: `POST /#ListTLSInspectionConfigurations`
- **Auth**: `sigv4`
- **Signature**: `def list_tls_inspection_configurations(x_amz_target: XAmzTargetListTlsInspectionConfigurationsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListTlsInspectionConfigurationsErrorBody]`
- **Error**: `ListTlsInspectionConfigurationsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListTlsInspectionConfigurationsOrStr` | `amazon_network_firewall/models/enums/x_amz_target_list_tls_inspection_configurations.py` |
| `ListTlsInspectionConfigurationsErrorBody` | `amazon_network_firewall/errors/list_tls_inspection_configurations_error.py` |

### client.aws_network_firewall.list_tags_for_resource

- **Route**: `POST /#ListTagsForResource`
- **Auth**: `sigv4`
- **Signature**: `def list_tags_for_resource(x_amz_target: XAmzTargetListTagsForResourceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListTagsForResourceErrorBody]`
- **Error**: `ListTagsForResourceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListTagsForResourceOrStr` | `amazon_network_firewall/models/enums/x_amz_target_list_tags_for_resource.py` |
| `ListTagsForResourceErrorBody` | `amazon_network_firewall/errors/list_tags_for_resource_error.py` |

### client.aws_network_firewall.put_resource_policy

- **Route**: `POST /#PutResourcePolicy`
- **Auth**: `sigv4`
- **Signature**: `def put_resource_policy(x_amz_target: XAmzTargetPutResourcePolicyOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, PutResourcePolicyErrorBody]`
- **Error**: `PutResourcePolicyErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetPutResourcePolicyOrStr` | `amazon_network_firewall/models/enums/x_amz_target_put_resource_policy.py` |
| `PutResourcePolicyErrorBody` | `amazon_network_firewall/errors/put_resource_policy_error.py` |

### client.aws_network_firewall.tag_resource

- **Route**: `POST /#TagResource`
- **Auth**: `sigv4`
- **Signature**: `def tag_resource(x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, TagResourceErrorBody]`
- **Error**: `TagResourceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetTagResourceOrStr` | `amazon_network_firewall/models/enums/x_amz_target_tag_resource.py` |
| `TagResourceErrorBody` | `amazon_network_firewall/errors/tag_resource_error.py` |

### client.aws_network_firewall.untag_resource

- **Route**: `POST /#UntagResource`
- **Auth**: `sigv4`
- **Signature**: `def untag_resource(x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UntagResourceErrorBody]`
- **Error**: `UntagResourceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUntagResourceOrStr` | `amazon_network_firewall/models/enums/x_amz_target_untag_resource.py` |
| `UntagResourceErrorBody` | `amazon_network_firewall/errors/untag_resource_error.py` |

### client.aws_network_firewall.update_firewall_delete_protection

- **Route**: `POST /#UpdateFirewallDeleteProtection`
- **Auth**: `sigv4`
- **Signature**: `def update_firewall_delete_protection(x_amz_target: XAmzTargetUpdateFirewallDeleteProtectionOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateFirewallDeleteProtectionErrorBody]`
- **Error**: `UpdateFirewallDeleteProtectionErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateFirewallDeleteProtectionOrStr` | `amazon_network_firewall/models/enums/x_amz_target_update_firewall_delete_protection.py` |
| `UpdateFirewallDeleteProtectionErrorBody` | `amazon_network_firewall/errors/update_firewall_delete_protection_error.py` |

### client.aws_network_firewall.update_firewall_description

- **Route**: `POST /#UpdateFirewallDescription`
- **Auth**: `sigv4`
- **Signature**: `def update_firewall_description(x_amz_target: XAmzTargetUpdateFirewallDescriptionOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateFirewallDescriptionErrorBody]`
- **Error**: `UpdateFirewallDescriptionErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateFirewallDescriptionOrStr` | `amazon_network_firewall/models/enums/x_amz_target_update_firewall_description.py` |
| `UpdateFirewallDescriptionErrorBody` | `amazon_network_firewall/errors/update_firewall_description_error.py` |

### client.aws_network_firewall.update_firewall_encryption_configuration

- **Route**: `POST /#UpdateFirewallEncryptionConfiguration`
- **Auth**: `sigv4`
- **Signature**: `def update_firewall_encryption_configuration(x_amz_target: XAmzTargetUpdateFirewallEncryptionConfigurationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateFirewallEncryptionConfigurationErrorBody]`
- **Error**: `UpdateFirewallEncryptionConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateFirewallEncryptionConfigurationOrStr` | `amazon_network_firewall/models/enums/x_amz_target_update_firewall_encryption_configuration.py` |
| `UpdateFirewallEncryptionConfigurationErrorBody` | `amazon_network_firewall/errors/update_firewall_encryption_configuration_error.py` |

### client.aws_network_firewall.update_firewall_policy

- **Route**: `POST /#UpdateFirewallPolicy`
- **Auth**: `sigv4`
- **Signature**: `def update_firewall_policy(x_amz_target: XAmzTargetUpdateFirewallPolicyOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateFirewallPolicyErrorBody]`
- **Error**: `UpdateFirewallPolicyErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateFirewallPolicyOrStr` | `amazon_network_firewall/models/enums/x_amz_target_update_firewall_policy.py` |
| `UpdateFirewallPolicyErrorBody` | `amazon_network_firewall/errors/update_firewall_policy_error.py` |

### client.aws_network_firewall.update_firewall_policy_change_protection

- **Route**: `POST /#UpdateFirewallPolicyChangeProtection`
- **Auth**: `sigv4`
- **Signature**: `def update_firewall_policy_change_protection(x_amz_target: XAmzTargetUpdateFirewallPolicyChangeProtectionOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateFirewallPolicyChangeProtectionErrorBody]`
- **Error**: `UpdateFirewallPolicyChangeProtectionErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateFirewallPolicyChangeProtectionOrStr` | `amazon_network_firewall/models/enums/x_amz_target_update_firewall_policy_change_protection.py` |
| `UpdateFirewallPolicyChangeProtectionErrorBody` | `amazon_network_firewall/errors/update_firewall_policy_change_protection_error.py` |

### client.aws_network_firewall.update_logging_configuration

- **Route**: `POST /#UpdateLoggingConfiguration`
- **Auth**: `sigv4`
- **Signature**: `def update_logging_configuration(x_amz_target: XAmzTargetUpdateLoggingConfigurationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateLoggingConfigurationErrorBody]`
- **Error**: `UpdateLoggingConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateLoggingConfigurationOrStr` | `amazon_network_firewall/models/enums/x_amz_target_update_logging_configuration.py` |
| `UpdateLoggingConfigurationErrorBody` | `amazon_network_firewall/errors/update_logging_configuration_error.py` |

### client.aws_network_firewall.update_rule_group

- **Route**: `POST /#UpdateRuleGroup`
- **Auth**: `sigv4`
- **Signature**: `def update_rule_group(x_amz_target: XAmzTargetUpdateRuleGroupOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateRuleGroupErrorBody]`
- **Error**: `UpdateRuleGroupErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateRuleGroupOrStr` | `amazon_network_firewall/models/enums/x_amz_target_update_rule_group.py` |
| `UpdateRuleGroupErrorBody` | `amazon_network_firewall/errors/update_rule_group_error.py` |

### client.aws_network_firewall.update_subnet_change_protection

- **Route**: `POST /#UpdateSubnetChangeProtection`
- **Auth**: `sigv4`
- **Signature**: `def update_subnet_change_protection(x_amz_target: XAmzTargetUpdateSubnetChangeProtectionOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateSubnetChangeProtectionErrorBody]`
- **Error**: `UpdateSubnetChangeProtectionErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateSubnetChangeProtectionOrStr` | `amazon_network_firewall/models/enums/x_amz_target_update_subnet_change_protection.py` |
| `UpdateSubnetChangeProtectionErrorBody` | `amazon_network_firewall/errors/update_subnet_change_protection_error.py` |

### client.aws_network_firewall.update_tls_inspection_configuration

- **Route**: `POST /#UpdateTLSInspectionConfiguration`
- **Auth**: `sigv4`
- **Signature**: `def update_tls_inspection_configuration(x_amz_target: XAmzTargetUpdateTlsInspectionConfigurationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateTlsInspectionConfigurationErrorBody]`
- **Error**: `UpdateTlsInspectionConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateTlsInspectionConfigurationOrStr` | `amazon_network_firewall/models/enums/x_amz_target_update_tls_inspection_configuration.py` |
| `UpdateTlsInspectionConfigurationErrorBody` | `amazon_network_firewall/errors/update_tls_inspection_configuration_error.py` |

