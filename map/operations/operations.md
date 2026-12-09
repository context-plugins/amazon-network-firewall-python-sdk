<!-- Generated file — do not edit; regenerated with the SDK. -->

# Operations — operations

Accessor: `client.operations` · Source: `amazon_network_firewall/apis/operations.py` · 20 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.operations.associate_availability_zones

- **Route**: `POST /#AssociateAvailabilityZones`
- **Auth**: `sigv4`
- **Signature**: `def associate_availability_zones(x_amz_target: XAmzTargetAwsNetworkFirewallOperationsApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, AssociateAvailabilityZonesErrorBody]`
- **Error**: `AssociateAvailabilityZonesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAwsNetworkFirewallOperationsApiOrStr` | `amazon_network_firewall/models/enums/x_amz_target_aws_network_firewall_operations_api.py` |
| `AssociateAvailabilityZonesErrorBody` | `amazon_network_firewall/errors/associate_availability_zones_error.py` |

### client.operations.attach_rule_groups_to_proxy_configuration

- **Route**: `POST /#AttachRuleGroupsToProxyConfiguration`
- **Auth**: `sigv4`
- **Signature**: `def attach_rule_groups_to_proxy_configuration(x_amz_target: XAmzTargetAttachRuleGroupsToProxyConfigurationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, AttachRuleGroupsToProxyConfigurationErrorBody]`
- **Error**: `AttachRuleGroupsToProxyConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAttachRuleGroupsToProxyConfigurationOrStr` | `amazon_network_firewall/models/enums/x_amz_target_attach_rule_groups_to_proxy_configuration.py` |
| `AttachRuleGroupsToProxyConfigurationErrorBody` | `amazon_network_firewall/errors/attach_rule_groups_to_proxy_configuration_error.py` |

### client.operations.describe_firewall_metadata

- **Route**: `POST /#DescribeFirewallMetadata`
- **Auth**: `sigv4`
- **Signature**: `def describe_firewall_metadata(x_amz_target: XAmzTargetDescribeFirewallMetadataOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeFirewallMetadataErrorBody]`
- **Error**: `DescribeFirewallMetadataErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeFirewallMetadataOrStr` | `amazon_network_firewall/models/enums/x_amz_target_describe_firewall_metadata.py` |
| `DescribeFirewallMetadataErrorBody` | `amazon_network_firewall/errors/describe_firewall_metadata_error.py` |

### client.operations.describe_flow_operation

- **Route**: `POST /#DescribeFlowOperation`
- **Auth**: `sigv4`
- **Signature**: `def describe_flow_operation(x_amz_target: XAmzTargetDescribeFlowOperationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeFlowOperationErrorBody]`
- **Error**: `DescribeFlowOperationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeFlowOperationOrStr` | `amazon_network_firewall/models/enums/x_amz_target_describe_flow_operation.py` |
| `DescribeFlowOperationErrorBody` | `amazon_network_firewall/errors/describe_flow_operation_error.py` |

### client.operations.describe_rule_group_summary

- **Route**: `POST /#DescribeRuleGroupSummary`
- **Auth**: `sigv4`
- **Signature**: `def describe_rule_group_summary(x_amz_target: XAmzTargetDescribeRuleGroupSummaryOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeRuleGroupSummaryErrorBody]`
- **Error**: `DescribeRuleGroupSummaryErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeRuleGroupSummaryOrStr` | `amazon_network_firewall/models/enums/x_amz_target_describe_rule_group_summary.py` |
| `DescribeRuleGroupSummaryErrorBody` | `amazon_network_firewall/errors/describe_rule_group_summary_error.py` |

### client.operations.detach_rule_groups_from_proxy_configuration

- **Route**: `POST /#DetachRuleGroupsFromProxyConfiguration`
- **Auth**: `sigv4`
- **Signature**: `def detach_rule_groups_from_proxy_configuration(x_amz_target: XAmzTargetDetachRuleGroupsFromProxyConfigurationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DetachRuleGroupsFromProxyConfigurationErrorBody]`
- **Error**: `DetachRuleGroupsFromProxyConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDetachRuleGroupsFromProxyConfigurationOrStr` | `amazon_network_firewall/models/enums/x_amz_target_detach_rule_groups_from_proxy_configuration.py` |
| `DetachRuleGroupsFromProxyConfigurationErrorBody` | `amazon_network_firewall/errors/detach_rule_groups_from_proxy_configuration_error.py` |

### client.operations.disassociate_availability_zones

- **Route**: `POST /#DisassociateAvailabilityZones`
- **Auth**: `sigv4`
- **Signature**: `def disassociate_availability_zones(x_amz_target: XAmzTargetDisassociateAvailabilityZonesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DisassociateAvailabilityZonesErrorBody]`
- **Error**: `DisassociateAvailabilityZonesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDisassociateAvailabilityZonesOrStr` | `amazon_network_firewall/models/enums/x_amz_target_disassociate_availability_zones.py` |
| `DisassociateAvailabilityZonesErrorBody` | `amazon_network_firewall/errors/disassociate_availability_zones_error.py` |

### client.operations.get_analysis_report_results

- **Route**: `POST /#GetAnalysisReportResults`
- **Auth**: `sigv4`
- **Signature**: `def get_analysis_report_results(x_amz_target: XAmzTargetGetAnalysisReportResultsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetAnalysisReportResultsErrorBody]`
- **Error**: `GetAnalysisReportResultsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetAnalysisReportResultsOrStr` | `amazon_network_firewall/models/enums/x_amz_target_get_analysis_report_results.py` |
| `GetAnalysisReportResultsErrorBody` | `amazon_network_firewall/errors/get_analysis_report_results_error.py` |

### client.operations.list_analysis_reports

- **Route**: `POST /#ListAnalysisReports`
- **Auth**: `sigv4`
- **Signature**: `def list_analysis_reports(x_amz_target: XAmzTargetListAnalysisReportsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListAnalysisReportsErrorBody]`
- **Error**: `ListAnalysisReportsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListAnalysisReportsOrStr` | `amazon_network_firewall/models/enums/x_amz_target_list_analysis_reports.py` |
| `ListAnalysisReportsErrorBody` | `amazon_network_firewall/errors/list_analysis_reports_error.py` |

### client.operations.list_firewall_policies_v2

- **Route**: `POST /#ListFirewallPoliciesV2`
- **Auth**: `sigv4`
- **Signature**: `def list_firewall_policies_v2(x_amz_target: XAmzTargetListFirewallPoliciesV2OrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListFirewallPoliciesV2ErrorBody]`
- **Error**: `ListFirewallPoliciesV2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListFirewallPoliciesV2OrStr` | `amazon_network_firewall/models/enums/x_amz_target_list_firewall_policies_v2.py` |
| `ListFirewallPoliciesV2ErrorBody` | `amazon_network_firewall/errors/list_firewall_policies_v2_error.py` |

### client.operations.list_flow_operation_results

- **Route**: `POST /#ListFlowOperationResults`
- **Auth**: `sigv4`
- **Signature**: `def list_flow_operation_results(x_amz_target: XAmzTargetListFlowOperationResultsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListFlowOperationResultsErrorBody]`
- **Error**: `ListFlowOperationResultsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListFlowOperationResultsOrStr` | `amazon_network_firewall/models/enums/x_amz_target_list_flow_operation_results.py` |
| `ListFlowOperationResultsErrorBody` | `amazon_network_firewall/errors/list_flow_operation_results_error.py` |

### client.operations.list_flow_operations

- **Route**: `POST /#ListFlowOperations`
- **Auth**: `sigv4`
- **Signature**: `def list_flow_operations(x_amz_target: XAmzTargetListFlowOperationsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListFlowOperationsErrorBody]`
- **Error**: `ListFlowOperationsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListFlowOperationsOrStr` | `amazon_network_firewall/models/enums/x_amz_target_list_flow_operations.py` |
| `ListFlowOperationsErrorBody` | `amazon_network_firewall/errors/list_flow_operations_error.py` |

### client.operations.start_analysis_report

- **Route**: `POST /#StartAnalysisReport`
- **Auth**: `sigv4`
- **Signature**: `def start_analysis_report(x_amz_target: XAmzTargetStartAnalysisReportOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, StartAnalysisReportErrorBody]`
- **Error**: `StartAnalysisReportErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetStartAnalysisReportOrStr` | `amazon_network_firewall/models/enums/x_amz_target_start_analysis_report.py` |
| `StartAnalysisReportErrorBody` | `amazon_network_firewall/errors/start_analysis_report_error.py` |

### client.operations.start_flow_capture

- **Route**: `POST /#StartFlowCapture`
- **Auth**: `sigv4`
- **Signature**: `def start_flow_capture(x_amz_target: XAmzTargetStartFlowCaptureOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, StartFlowCaptureErrorBody]`
- **Error**: `StartFlowCaptureErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetStartFlowCaptureOrStr` | `amazon_network_firewall/models/enums/x_amz_target_start_flow_capture.py` |
| `StartFlowCaptureErrorBody` | `amazon_network_firewall/errors/start_flow_capture_error.py` |

### client.operations.start_flow_flush

- **Route**: `POST /#StartFlowFlush`
- **Auth**: `sigv4`
- **Signature**: `def start_flow_flush(x_amz_target: XAmzTargetStartFlowFlushOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, StartFlowFlushErrorBody]`
- **Error**: `StartFlowFlushErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetStartFlowFlushOrStr` | `amazon_network_firewall/models/enums/x_amz_target_start_flow_flush.py` |
| `StartFlowFlushErrorBody` | `amazon_network_firewall/errors/start_flow_flush_error.py` |

### client.operations.update_availability_zone_change_protection

- **Route**: `POST /#UpdateAvailabilityZoneChangeProtection`
- **Auth**: `sigv4`
- **Signature**: `def update_availability_zone_change_protection(x_amz_target: XAmzTargetUpdateAvailabilityZoneChangeProtectionOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateAvailabilityZoneChangeProtectionErrorBody]`
- **Error**: `UpdateAvailabilityZoneChangeProtectionErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateAvailabilityZoneChangeProtectionOrStr` | `amazon_network_firewall/models/enums/x_amz_target_update_availability_zone_change_protection.py` |
| `UpdateAvailabilityZoneChangeProtectionErrorBody` | `amazon_network_firewall/errors/update_availability_zone_change_protection_error.py` |

### client.operations.update_firewall_analysis_settings

- **Route**: `POST /#UpdateFirewallAnalysisSettings`
- **Auth**: `sigv4`
- **Signature**: `def update_firewall_analysis_settings(x_amz_target: XAmzTargetUpdateFirewallAnalysisSettingsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateFirewallAnalysisSettingsErrorBody]`
- **Error**: `UpdateFirewallAnalysisSettingsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateFirewallAnalysisSettingsOrStr` | `amazon_network_firewall/models/enums/x_amz_target_update_firewall_analysis_settings.py` |
| `UpdateFirewallAnalysisSettingsErrorBody` | `amazon_network_firewall/errors/update_firewall_analysis_settings_error.py` |

### client.operations.update_proxy_rule_group_priorities

- **Route**: `POST /#UpdateProxyRuleGroupPriorities`
- **Auth**: `sigv4`
- **Signature**: `def update_proxy_rule_group_priorities(x_amz_target: XAmzTargetUpdateProxyRuleGroupPrioritiesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateProxyRuleGroupPrioritiesErrorBody]`
- **Error**: `UpdateProxyRuleGroupPrioritiesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateProxyRuleGroupPrioritiesOrStr` | `amazon_network_firewall/models/enums/x_amz_target_update_proxy_rule_group_priorities.py` |
| `UpdateProxyRuleGroupPrioritiesErrorBody` | `amazon_network_firewall/errors/update_proxy_rule_group_priorities_error.py` |

### client.operations.update_proxy_rule_priorities

- **Route**: `POST /#UpdateProxyRulePriorities`
- **Auth**: `sigv4`
- **Signature**: `def update_proxy_rule_priorities(x_amz_target: XAmzTargetUpdateProxyRulePrioritiesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateProxyRulePrioritiesErrorBody]`
- **Error**: `UpdateProxyRulePrioritiesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateProxyRulePrioritiesOrStr` | `amazon_network_firewall/models/enums/x_amz_target_update_proxy_rule_priorities.py` |
| `UpdateProxyRulePrioritiesErrorBody` | `amazon_network_firewall/errors/update_proxy_rule_priorities_error.py` |

### client.operations.update_proxy_settings

- **Route**: `POST /#UpdateProxySettings`
- **Auth**: `sigv4`
- **Signature**: `def update_proxy_settings(x_amz_target: XAmzTargetUpdateProxySettingsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateProxySettingsErrorBody]`
- **Error**: `UpdateProxySettingsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateProxySettingsOrStr` | `amazon_network_firewall/models/enums/x_amz_target_update_proxy_settings.py` |
| `UpdateProxySettingsErrorBody` | `amazon_network_firewall/errors/update_proxy_settings_error.py` |

