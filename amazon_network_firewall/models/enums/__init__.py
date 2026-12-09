from .action import Action, ActionOrStr
from .action_aws_network_firewall_proxy_rule_api import (
    ActionAwsNetworkFirewallProxyRuleApi,
    ActionAwsNetworkFirewallProxyRuleApiOrStr,
)
from .action_firewall_rule import ActionFirewallRule, ActionFirewallRuleOrStr
from .action_ips_rule_group_override import ActionIpsRuleGroupOverride, ActionIpsRuleGroupOverrideOrStr
from .action_route53_resolved_ip_validation import (
    ActionRoute53ResolvedIpValidation,
    ActionRoute53ResolvedIpValidationOrStr,
)
from .action_scope import ActionScope, ActionScopeOrStr
from .action_stateful_rule import ActionStatefulRule, ActionStatefulRuleOrStr
from .action_update_proxy_rule_request import ActionUpdateProxyRuleRequest, ActionUpdateProxyRuleRequestOrStr
from .analysis_type import AnalysisType, AnalysisTypeOrStr
from .code import Code, CodeOrStr
from .configuration_sync_state_summary import ConfigurationSyncStateSummary, ConfigurationSyncStateSummaryOrStr
from .direction import Direction, DirectionOrStr
from .dns_expiry_exception_policy import DnsExpiryExceptionPolicy, DnsExpiryExceptionPolicyOrStr
from .enabled_analysis_type import EnabledAnalysisType, EnabledAnalysisTypeOrStr
from .firewall_default_action import FirewallDefaultAction, FirewallDefaultActionOrStr
from .firewall_policy_status import FirewallPolicyStatus, FirewallPolicyStatusOrStr
from .firewall_policy_v2_status import FirewallPolicyV2Status, FirewallPolicyV2StatusOrStr
from .flag import Flag, FlagOrStr
from .flow_operation_status import FlowOperationStatus, FlowOperationStatusOrStr
from .flow_operation_type import FlowOperationType, FlowOperationTypeOrStr
from .flow_operation_type_list_flow_operations_request import (
    FlowOperationTypeListFlowOperationsRequest,
    FlowOperationTypeListFlowOperationsRequestOrStr,
)
from .generated_rules_type import GeneratedRulesType, GeneratedRulesTypeOrStr
from .hook import Hook, HookOrStr
from .identified_type import IdentifiedType, IdentifiedTypeOrStr
from .ip_address_type import IpAddressType, IpAddressTypeOrStr
from .ip_address_type_aws_network_firewall_operations_api import (
    IpAddressTypeAwsNetworkFirewallOperationsApi,
    IpAddressTypeAwsNetworkFirewallOperationsApiOrStr,
)
from .log_destination_type import LogDestinationType, LogDestinationTypeOrStr
from .log_type import LogType, LogTypeOrStr
from .managed_type import ManagedType, ManagedTypeOrStr
from .mask import Mask, MaskOrStr
from .policy_mode import PolicyMode, PolicyModeOrStr
from .post_response import PostResponse, PostResponseOrStr
from .pre_dns import PreDns, PreDnsOrStr
from .pre_request import PreRequest, PreRequestOrStr
from .protocol import Protocol, ProtocolOrStr
from .protocol_firewall_rule import ProtocolFirewallRule, ProtocolFirewallRuleOrStr
from .proxy_modify_state import ProxyModifyState, ProxyModifyStateOrStr
from .proxy_state import ProxyState, ProxyStateOrStr
from .revoked_status_action import RevokedStatusAction, RevokedStatusActionOrStr
from .rule_group_request_phase import RuleGroupRequestPhase, RuleGroupRequestPhaseOrStr
from .rule_group_status import RuleGroupStatus, RuleGroupStatusOrStr
from .rule_option_summary_configuration import RuleOptionSummaryConfiguration, RuleOptionSummaryConfigurationOrStr
from .rule_order import RuleOrder, RuleOrderOrStr
from .rule_order_stateful_rule_options import RuleOrderStatefulRuleOptions, RuleOrderStatefulRuleOptionsOrStr
from .rule_output_format import RuleOutputFormat, RuleOutputFormatOrStr
from .rule_output_format_aws_network_firewall_firewall_policy_v2_api import (
    RuleOutputFormatAwsNetworkFirewallFirewallPolicyV2Api,
    RuleOutputFormatAwsNetworkFirewallFirewallPolicyV2ApiOrStr,
)
from .scope import Scope, ScopeOrStr
from .status import Status, StatusOrStr
from .status_aws_network_firewall_container_association_api import (
    StatusAwsNetworkFirewallContainerAssociationApi,
    StatusAwsNetworkFirewallContainerAssociationApiOrStr,
)
from .status_delete_container_association_response import (
    StatusDeleteContainerAssociationResponse,
    StatusDeleteContainerAssociationResponseOrStr,
)
from .status_firewall_status import StatusFirewallStatus, StatusFirewallStatusOrStr
from .status_nat_gateway_attachment import StatusNatGatewayAttachment, StatusNatGatewayAttachmentOrStr
from .status_variant_tirdpg import StatusVariantTirdpg, StatusVariantTirdpgOrStr
from .status_vpc_endpoint_association_status import (
    StatusVpcEndpointAssociationStatus,
    StatusVpcEndpointAssociationStatusOrStr,
)
from .stream_exception_policy import StreamExceptionPolicy, StreamExceptionPolicyOrStr
from .stream_exception_policy_aws_network_firewall_firewall_policy_v2_api import (
    StreamExceptionPolicyAwsNetworkFirewallFirewallPolicyV2Api,
    StreamExceptionPolicyAwsNetworkFirewallFirewallPolicyV2ApiOrStr,
)
from .subscription_status import SubscriptionStatus, SubscriptionStatusOrStr
from .sync_status import SyncStatus, SyncStatusOrStr
from .target_type import TargetType, TargetTypeOrStr
from .tls_inspection_configuration_status import TlsInspectionConfigurationStatus, TlsInspectionConfigurationStatusOrStr
from .tls_intercept_mode import TlsInterceptMode, TlsInterceptModeOrStr
from .transit_gateway_attachment_status import TransitGatewayAttachmentStatus, TransitGatewayAttachmentStatusOrStr
from .transit_gateway_attachment_status_delete_network_firewall_transit_gateway_attachment_response import (
    TransitGatewayAttachmentStatusDeleteNetworkFirewallTransitGatewayAttachmentResponse,
    TransitGatewayAttachmentStatusDeleteNetworkFirewallTransitGatewayAttachmentResponseOrStr,
)
from .transit_gateway_attachment_status_reject_network_firewall_transit_gateway_attachment_response import (
    TransitGatewayAttachmentStatusRejectNetworkFirewallTransitGatewayAttachmentResponse,
    TransitGatewayAttachmentStatusRejectNetworkFirewallTransitGatewayAttachmentResponseOrStr,
)
from .type import Type, TypeOrStr
from .type_aws_network_firewall_container_association_api import (
    TypeAwsNetworkFirewallContainerAssociationApi,
    TypeAwsNetworkFirewallContainerAssociationApiOrStr,
)
from .type_aws_network_firewall_operations_api import (
    TypeAwsNetworkFirewallOperationsApi,
    TypeAwsNetworkFirewallOperationsApiOrStr,
)
from .type_list_rule_groups_request import TypeListRuleGroupsRequest, TypeListRuleGroupsRequestOrStr
from .type_listener_property import TypeListenerProperty, TypeListenerPropertyOrStr
from .type_stateful import TypeStateful, TypeStatefulOrStr
from .type_stateless import TypeStateless, TypeStatelessOrStr
from .type_update_container_association_request import (
    TypeUpdateContainerAssociationRequest,
    TypeUpdateContainerAssociationRequestOrStr,
)
from .type_variant_hehysz import TypeVariantHehysz, TypeVariantHehyszOrStr
from .unknown_status_action import UnknownStatusAction, UnknownStatusActionOrStr
from .x_amz_target import XAmzTarget, XAmzTargetOrStr
from .x_amz_target_associate_subnets import XAmzTargetAssociateSubnets, XAmzTargetAssociateSubnetsOrStr
from .x_amz_target_attach_rule_groups_to_proxy_configuration import (
    XAmzTargetAttachRuleGroupsToProxyConfiguration,
    XAmzTargetAttachRuleGroupsToProxyConfigurationOrStr,
)
from .x_amz_target_aws_network_firewall_container_association_api import (
    XAmzTargetAwsNetworkFirewallContainerAssociationApi,
    XAmzTargetAwsNetworkFirewallContainerAssociationApiOrStr,
)
from .x_amz_target_aws_network_firewall_firewall_policy_v2_api import (
    XAmzTargetAwsNetworkFirewallFirewallPolicyV2Api,
    XAmzTargetAwsNetworkFirewallFirewallPolicyV2ApiOrStr,
)
from .x_amz_target_aws_network_firewall_network_firewall_transit_gateway_attachment_api import (
    XAmzTargetAwsNetworkFirewallNetworkFirewallTransitGatewayAttachmentApi,
    XAmzTargetAwsNetworkFirewallNetworkFirewallTransitGatewayAttachmentApiOrStr,
)
from .x_amz_target_aws_network_firewall_operations_api import (
    XAmzTargetAwsNetworkFirewallOperationsApi,
    XAmzTargetAwsNetworkFirewallOperationsApiOrStr,
)
from .x_amz_target_aws_network_firewall_proxy_api import (
    XAmzTargetAwsNetworkFirewallProxyApi,
    XAmzTargetAwsNetworkFirewallProxyApiOrStr,
)
from .x_amz_target_aws_network_firewall_proxy_configuration_api import (
    XAmzTargetAwsNetworkFirewallProxyConfigurationApi,
    XAmzTargetAwsNetworkFirewallProxyConfigurationApiOrStr,
)
from .x_amz_target_aws_network_firewall_proxy_rule_api import (
    XAmzTargetAwsNetworkFirewallProxyRuleApi,
    XAmzTargetAwsNetworkFirewallProxyRuleApiOrStr,
)
from .x_amz_target_aws_network_firewall_proxy_rule_group_api import (
    XAmzTargetAwsNetworkFirewallProxyRuleGroupApi,
    XAmzTargetAwsNetworkFirewallProxyRuleGroupApiOrStr,
)
from .x_amz_target_aws_network_firewall_vpc_endpoint_association_api import (
    XAmzTargetAwsNetworkFirewallVpcEndpointAssociationApi,
    XAmzTargetAwsNetworkFirewallVpcEndpointAssociationApiOrStr,
)
from .x_amz_target_create_firewall import XAmzTargetCreateFirewall, XAmzTargetCreateFirewallOrStr
from .x_amz_target_create_firewall_policy import XAmzTargetCreateFirewallPolicy, XAmzTargetCreateFirewallPolicyOrStr
from .x_amz_target_create_rule_group import XAmzTargetCreateRuleGroup, XAmzTargetCreateRuleGroupOrStr
from .x_amz_target_create_tls_inspection_configuration import (
    XAmzTargetCreateTlsInspectionConfiguration,
    XAmzTargetCreateTlsInspectionConfigurationOrStr,
)
from .x_amz_target_delete_container_association import (
    XAmzTargetDeleteContainerAssociation,
    XAmzTargetDeleteContainerAssociationOrStr,
)
from .x_amz_target_delete_firewall import XAmzTargetDeleteFirewall, XAmzTargetDeleteFirewallOrStr
from .x_amz_target_delete_firewall_policy import XAmzTargetDeleteFirewallPolicy, XAmzTargetDeleteFirewallPolicyOrStr
from .x_amz_target_delete_firewall_policy_v2 import (
    XAmzTargetDeleteFirewallPolicyV2,
    XAmzTargetDeleteFirewallPolicyV2OrStr,
)
from .x_amz_target_delete_network_firewall_transit_gateway_attachment import (
    XAmzTargetDeleteNetworkFirewallTransitGatewayAttachment,
    XAmzTargetDeleteNetworkFirewallTransitGatewayAttachmentOrStr,
)
from .x_amz_target_delete_proxy import XAmzTargetDeleteProxy, XAmzTargetDeleteProxyOrStr
from .x_amz_target_delete_proxy_configuration import (
    XAmzTargetDeleteProxyConfiguration,
    XAmzTargetDeleteProxyConfigurationOrStr,
)
from .x_amz_target_delete_proxy_rule_group import XAmzTargetDeleteProxyRuleGroup, XAmzTargetDeleteProxyRuleGroupOrStr
from .x_amz_target_delete_proxy_rules import XAmzTargetDeleteProxyRules, XAmzTargetDeleteProxyRulesOrStr
from .x_amz_target_delete_resource_policy import XAmzTargetDeleteResourcePolicy, XAmzTargetDeleteResourcePolicyOrStr
from .x_amz_target_delete_rule_group import XAmzTargetDeleteRuleGroup, XAmzTargetDeleteRuleGroupOrStr
from .x_amz_target_delete_tls_inspection_configuration import (
    XAmzTargetDeleteTlsInspectionConfiguration,
    XAmzTargetDeleteTlsInspectionConfigurationOrStr,
)
from .x_amz_target_delete_vpc_endpoint_association import (
    XAmzTargetDeleteVpcEndpointAssociation,
    XAmzTargetDeleteVpcEndpointAssociationOrStr,
)
from .x_amz_target_describe_container_association import (
    XAmzTargetDescribeContainerAssociation,
    XAmzTargetDescribeContainerAssociationOrStr,
)
from .x_amz_target_describe_firewall import XAmzTargetDescribeFirewall, XAmzTargetDescribeFirewallOrStr
from .x_amz_target_describe_firewall_metadata import (
    XAmzTargetDescribeFirewallMetadata,
    XAmzTargetDescribeFirewallMetadataOrStr,
)
from .x_amz_target_describe_firewall_policy import (
    XAmzTargetDescribeFirewallPolicy,
    XAmzTargetDescribeFirewallPolicyOrStr,
)
from .x_amz_target_describe_firewall_policy_v2 import (
    XAmzTargetDescribeFirewallPolicyV2,
    XAmzTargetDescribeFirewallPolicyV2OrStr,
)
from .x_amz_target_describe_flow_operation import XAmzTargetDescribeFlowOperation, XAmzTargetDescribeFlowOperationOrStr
from .x_amz_target_describe_logging_configuration import (
    XAmzTargetDescribeLoggingConfiguration,
    XAmzTargetDescribeLoggingConfigurationOrStr,
)
from .x_amz_target_describe_proxy import XAmzTargetDescribeProxy, XAmzTargetDescribeProxyOrStr
from .x_amz_target_describe_proxy_configuration import (
    XAmzTargetDescribeProxyConfiguration,
    XAmzTargetDescribeProxyConfigurationOrStr,
)
from .x_amz_target_describe_proxy_rule import XAmzTargetDescribeProxyRule, XAmzTargetDescribeProxyRuleOrStr
from .x_amz_target_describe_proxy_rule_group import (
    XAmzTargetDescribeProxyRuleGroup,
    XAmzTargetDescribeProxyRuleGroupOrStr,
)
from .x_amz_target_describe_resource_policy import (
    XAmzTargetDescribeResourcePolicy,
    XAmzTargetDescribeResourcePolicyOrStr,
)
from .x_amz_target_describe_rule_group import XAmzTargetDescribeRuleGroup, XAmzTargetDescribeRuleGroupOrStr
from .x_amz_target_describe_rule_group_metadata import (
    XAmzTargetDescribeRuleGroupMetadata,
    XAmzTargetDescribeRuleGroupMetadataOrStr,
)
from .x_amz_target_describe_rule_group_summary import (
    XAmzTargetDescribeRuleGroupSummary,
    XAmzTargetDescribeRuleGroupSummaryOrStr,
)
from .x_amz_target_describe_tls_inspection_configuration import (
    XAmzTargetDescribeTlsInspectionConfiguration,
    XAmzTargetDescribeTlsInspectionConfigurationOrStr,
)
from .x_amz_target_describe_vpc_endpoint_association import (
    XAmzTargetDescribeVpcEndpointAssociation,
    XAmzTargetDescribeVpcEndpointAssociationOrStr,
)
from .x_amz_target_detach_rule_groups_from_proxy_configuration import (
    XAmzTargetDetachRuleGroupsFromProxyConfiguration,
    XAmzTargetDetachRuleGroupsFromProxyConfigurationOrStr,
)
from .x_amz_target_disassociate_availability_zones import (
    XAmzTargetDisassociateAvailabilityZones,
    XAmzTargetDisassociateAvailabilityZonesOrStr,
)
from .x_amz_target_disassociate_subnets import XAmzTargetDisassociateSubnets, XAmzTargetDisassociateSubnetsOrStr
from .x_amz_target_get_analysis_report_results import (
    XAmzTargetGetAnalysisReportResults,
    XAmzTargetGetAnalysisReportResultsOrStr,
)
from .x_amz_target_list_analysis_reports import XAmzTargetListAnalysisReports, XAmzTargetListAnalysisReportsOrStr
from .x_amz_target_list_container_associations import (
    XAmzTargetListContainerAssociations,
    XAmzTargetListContainerAssociationsOrStr,
)
from .x_amz_target_list_firewall_policies import XAmzTargetListFirewallPolicies, XAmzTargetListFirewallPoliciesOrStr
from .x_amz_target_list_firewall_policies_v2 import (
    XAmzTargetListFirewallPoliciesV2,
    XAmzTargetListFirewallPoliciesV2OrStr,
)
from .x_amz_target_list_firewalls import XAmzTargetListFirewalls, XAmzTargetListFirewallsOrStr
from .x_amz_target_list_flow_operation_results import (
    XAmzTargetListFlowOperationResults,
    XAmzTargetListFlowOperationResultsOrStr,
)
from .x_amz_target_list_flow_operations import XAmzTargetListFlowOperations, XAmzTargetListFlowOperationsOrStr
from .x_amz_target_list_proxies import XAmzTargetListProxies, XAmzTargetListProxiesOrStr
from .x_amz_target_list_proxy_configurations import (
    XAmzTargetListProxyConfigurations,
    XAmzTargetListProxyConfigurationsOrStr,
)
from .x_amz_target_list_proxy_rule_groups import XAmzTargetListProxyRuleGroups, XAmzTargetListProxyRuleGroupsOrStr
from .x_amz_target_list_rule_groups import XAmzTargetListRuleGroups, XAmzTargetListRuleGroupsOrStr
from .x_amz_target_list_tags_for_resource import XAmzTargetListTagsForResource, XAmzTargetListTagsForResourceOrStr
from .x_amz_target_list_tls_inspection_configurations import (
    XAmzTargetListTlsInspectionConfigurations,
    XAmzTargetListTlsInspectionConfigurationsOrStr,
)
from .x_amz_target_list_vpc_endpoint_associations import (
    XAmzTargetListVpcEndpointAssociations,
    XAmzTargetListVpcEndpointAssociationsOrStr,
)
from .x_amz_target_put_resource_policy import XAmzTargetPutResourcePolicy, XAmzTargetPutResourcePolicyOrStr
from .x_amz_target_reject_network_firewall_transit_gateway_attachment import (
    XAmzTargetRejectNetworkFirewallTransitGatewayAttachment,
    XAmzTargetRejectNetworkFirewallTransitGatewayAttachmentOrStr,
)
from .x_amz_target_start_analysis_report import XAmzTargetStartAnalysisReport, XAmzTargetStartAnalysisReportOrStr
from .x_amz_target_start_flow_capture import XAmzTargetStartFlowCapture, XAmzTargetStartFlowCaptureOrStr
from .x_amz_target_start_flow_flush import XAmzTargetStartFlowFlush, XAmzTargetStartFlowFlushOrStr
from .x_amz_target_tag_resource import XAmzTargetTagResource, XAmzTargetTagResourceOrStr
from .x_amz_target_untag_resource import XAmzTargetUntagResource, XAmzTargetUntagResourceOrStr
from .x_amz_target_update_availability_zone_change_protection import (
    XAmzTargetUpdateAvailabilityZoneChangeProtection,
    XAmzTargetUpdateAvailabilityZoneChangeProtectionOrStr,
)
from .x_amz_target_update_container_association import (
    XAmzTargetUpdateContainerAssociation,
    XAmzTargetUpdateContainerAssociationOrStr,
)
from .x_amz_target_update_firewall_analysis_settings import (
    XAmzTargetUpdateFirewallAnalysisSettings,
    XAmzTargetUpdateFirewallAnalysisSettingsOrStr,
)
from .x_amz_target_update_firewall_delete_protection import (
    XAmzTargetUpdateFirewallDeleteProtection,
    XAmzTargetUpdateFirewallDeleteProtectionOrStr,
)
from .x_amz_target_update_firewall_description import (
    XAmzTargetUpdateFirewallDescription,
    XAmzTargetUpdateFirewallDescriptionOrStr,
)
from .x_amz_target_update_firewall_encryption_configuration import (
    XAmzTargetUpdateFirewallEncryptionConfiguration,
    XAmzTargetUpdateFirewallEncryptionConfigurationOrStr,
)
from .x_amz_target_update_firewall_policy import XAmzTargetUpdateFirewallPolicy, XAmzTargetUpdateFirewallPolicyOrStr
from .x_amz_target_update_firewall_policy_change_protection import (
    XAmzTargetUpdateFirewallPolicyChangeProtection,
    XAmzTargetUpdateFirewallPolicyChangeProtectionOrStr,
)
from .x_amz_target_update_firewall_policy_v2 import (
    XAmzTargetUpdateFirewallPolicyV2,
    XAmzTargetUpdateFirewallPolicyV2OrStr,
)
from .x_amz_target_update_logging_configuration import (
    XAmzTargetUpdateLoggingConfiguration,
    XAmzTargetUpdateLoggingConfigurationOrStr,
)
from .x_amz_target_update_proxy import XAmzTargetUpdateProxy, XAmzTargetUpdateProxyOrStr
from .x_amz_target_update_proxy_configuration import (
    XAmzTargetUpdateProxyConfiguration,
    XAmzTargetUpdateProxyConfigurationOrStr,
)
from .x_amz_target_update_proxy_rule import XAmzTargetUpdateProxyRule, XAmzTargetUpdateProxyRuleOrStr
from .x_amz_target_update_proxy_rule_group_priorities import (
    XAmzTargetUpdateProxyRuleGroupPriorities,
    XAmzTargetUpdateProxyRuleGroupPrioritiesOrStr,
)
from .x_amz_target_update_proxy_rule_priorities import (
    XAmzTargetUpdateProxyRulePriorities,
    XAmzTargetUpdateProxyRulePrioritiesOrStr,
)
from .x_amz_target_update_proxy_settings import XAmzTargetUpdateProxySettings, XAmzTargetUpdateProxySettingsOrStr
from .x_amz_target_update_rule_group import XAmzTargetUpdateRuleGroup, XAmzTargetUpdateRuleGroupOrStr
from .x_amz_target_update_subnet_change_protection import (
    XAmzTargetUpdateSubnetChangeProtection,
    XAmzTargetUpdateSubnetChangeProtectionOrStr,
)
from .x_amz_target_update_tls_inspection_configuration import (
    XAmzTargetUpdateTlsInspectionConfiguration,
    XAmzTargetUpdateTlsInspectionConfigurationOrStr,
)

__all__ = [
    "Action",
    "ActionAwsNetworkFirewallProxyRuleApi",
    "ActionAwsNetworkFirewallProxyRuleApiOrStr",
    "ActionFirewallRule",
    "ActionFirewallRuleOrStr",
    "ActionIpsRuleGroupOverride",
    "ActionIpsRuleGroupOverrideOrStr",
    "ActionOrStr",
    "ActionRoute53ResolvedIpValidation",
    "ActionRoute53ResolvedIpValidationOrStr",
    "ActionScope",
    "ActionScopeOrStr",
    "ActionStatefulRule",
    "ActionStatefulRuleOrStr",
    "ActionUpdateProxyRuleRequest",
    "ActionUpdateProxyRuleRequestOrStr",
    "AnalysisType",
    "AnalysisTypeOrStr",
    "Code",
    "CodeOrStr",
    "ConfigurationSyncStateSummary",
    "ConfigurationSyncStateSummaryOrStr",
    "Direction",
    "DirectionOrStr",
    "DnsExpiryExceptionPolicy",
    "DnsExpiryExceptionPolicyOrStr",
    "EnabledAnalysisType",
    "EnabledAnalysisTypeOrStr",
    "FirewallDefaultAction",
    "FirewallDefaultActionOrStr",
    "FirewallPolicyStatus",
    "FirewallPolicyStatusOrStr",
    "FirewallPolicyV2Status",
    "FirewallPolicyV2StatusOrStr",
    "Flag",
    "FlagOrStr",
    "FlowOperationStatus",
    "FlowOperationStatusOrStr",
    "FlowOperationType",
    "FlowOperationTypeListFlowOperationsRequest",
    "FlowOperationTypeListFlowOperationsRequestOrStr",
    "FlowOperationTypeOrStr",
    "GeneratedRulesType",
    "GeneratedRulesTypeOrStr",
    "Hook",
    "HookOrStr",
    "IdentifiedType",
    "IdentifiedTypeOrStr",
    "IpAddressType",
    "IpAddressTypeAwsNetworkFirewallOperationsApi",
    "IpAddressTypeAwsNetworkFirewallOperationsApiOrStr",
    "IpAddressTypeOrStr",
    "LogDestinationType",
    "LogDestinationTypeOrStr",
    "LogType",
    "LogTypeOrStr",
    "ManagedType",
    "ManagedTypeOrStr",
    "Mask",
    "MaskOrStr",
    "PolicyMode",
    "PolicyModeOrStr",
    "PostResponse",
    "PostResponseOrStr",
    "PreDns",
    "PreDnsOrStr",
    "PreRequest",
    "PreRequestOrStr",
    "Protocol",
    "ProtocolFirewallRule",
    "ProtocolFirewallRuleOrStr",
    "ProtocolOrStr",
    "ProxyModifyState",
    "ProxyModifyStateOrStr",
    "ProxyState",
    "ProxyStateOrStr",
    "RevokedStatusAction",
    "RevokedStatusActionOrStr",
    "RuleGroupRequestPhase",
    "RuleGroupRequestPhaseOrStr",
    "RuleGroupStatus",
    "RuleGroupStatusOrStr",
    "RuleOptionSummaryConfiguration",
    "RuleOptionSummaryConfigurationOrStr",
    "RuleOrder",
    "RuleOrderOrStr",
    "RuleOrderStatefulRuleOptions",
    "RuleOrderStatefulRuleOptionsOrStr",
    "RuleOutputFormat",
    "RuleOutputFormatAwsNetworkFirewallFirewallPolicyV2Api",
    "RuleOutputFormatAwsNetworkFirewallFirewallPolicyV2ApiOrStr",
    "RuleOutputFormatOrStr",
    "Scope",
    "ScopeOrStr",
    "Status",
    "StatusAwsNetworkFirewallContainerAssociationApi",
    "StatusAwsNetworkFirewallContainerAssociationApiOrStr",
    "StatusDeleteContainerAssociationResponse",
    "StatusDeleteContainerAssociationResponseOrStr",
    "StatusFirewallStatus",
    "StatusFirewallStatusOrStr",
    "StatusNatGatewayAttachment",
    "StatusNatGatewayAttachmentOrStr",
    "StatusOrStr",
    "StatusVariantTirdpg",
    "StatusVariantTirdpgOrStr",
    "StatusVpcEndpointAssociationStatus",
    "StatusVpcEndpointAssociationStatusOrStr",
    "StreamExceptionPolicy",
    "StreamExceptionPolicyAwsNetworkFirewallFirewallPolicyV2Api",
    "StreamExceptionPolicyAwsNetworkFirewallFirewallPolicyV2ApiOrStr",
    "StreamExceptionPolicyOrStr",
    "SubscriptionStatus",
    "SubscriptionStatusOrStr",
    "SyncStatus",
    "SyncStatusOrStr",
    "TargetType",
    "TargetTypeOrStr",
    "TlsInspectionConfigurationStatus",
    "TlsInspectionConfigurationStatusOrStr",
    "TlsInterceptMode",
    "TlsInterceptModeOrStr",
    "TransitGatewayAttachmentStatus",
    "TransitGatewayAttachmentStatusDeleteNetworkFirewallTransitGatewayAttachmentResponse",
    "TransitGatewayAttachmentStatusDeleteNetworkFirewallTransitGatewayAttachmentResponseOrStr",
    "TransitGatewayAttachmentStatusOrStr",
    "TransitGatewayAttachmentStatusRejectNetworkFirewallTransitGatewayAttachmentResponse",
    "TransitGatewayAttachmentStatusRejectNetworkFirewallTransitGatewayAttachmentResponseOrStr",
    "Type",
    "TypeAwsNetworkFirewallContainerAssociationApi",
    "TypeAwsNetworkFirewallContainerAssociationApiOrStr",
    "TypeAwsNetworkFirewallOperationsApi",
    "TypeAwsNetworkFirewallOperationsApiOrStr",
    "TypeListRuleGroupsRequest",
    "TypeListRuleGroupsRequestOrStr",
    "TypeListenerProperty",
    "TypeListenerPropertyOrStr",
    "TypeOrStr",
    "TypeStateful",
    "TypeStatefulOrStr",
    "TypeStateless",
    "TypeStatelessOrStr",
    "TypeUpdateContainerAssociationRequest",
    "TypeUpdateContainerAssociationRequestOrStr",
    "TypeVariantHehysz",
    "TypeVariantHehyszOrStr",
    "UnknownStatusAction",
    "UnknownStatusActionOrStr",
    "XAmzTarget",
    "XAmzTargetAssociateSubnets",
    "XAmzTargetAssociateSubnetsOrStr",
    "XAmzTargetAttachRuleGroupsToProxyConfiguration",
    "XAmzTargetAttachRuleGroupsToProxyConfigurationOrStr",
    "XAmzTargetAwsNetworkFirewallContainerAssociationApi",
    "XAmzTargetAwsNetworkFirewallContainerAssociationApiOrStr",
    "XAmzTargetAwsNetworkFirewallFirewallPolicyV2Api",
    "XAmzTargetAwsNetworkFirewallFirewallPolicyV2ApiOrStr",
    "XAmzTargetAwsNetworkFirewallNetworkFirewallTransitGatewayAttachmentApi",
    "XAmzTargetAwsNetworkFirewallNetworkFirewallTransitGatewayAttachmentApiOrStr",
    "XAmzTargetAwsNetworkFirewallOperationsApi",
    "XAmzTargetAwsNetworkFirewallOperationsApiOrStr",
    "XAmzTargetAwsNetworkFirewallProxyApi",
    "XAmzTargetAwsNetworkFirewallProxyApiOrStr",
    "XAmzTargetAwsNetworkFirewallProxyConfigurationApi",
    "XAmzTargetAwsNetworkFirewallProxyConfigurationApiOrStr",
    "XAmzTargetAwsNetworkFirewallProxyRuleApi",
    "XAmzTargetAwsNetworkFirewallProxyRuleApiOrStr",
    "XAmzTargetAwsNetworkFirewallProxyRuleGroupApi",
    "XAmzTargetAwsNetworkFirewallProxyRuleGroupApiOrStr",
    "XAmzTargetAwsNetworkFirewallVpcEndpointAssociationApi",
    "XAmzTargetAwsNetworkFirewallVpcEndpointAssociationApiOrStr",
    "XAmzTargetCreateFirewall",
    "XAmzTargetCreateFirewallOrStr",
    "XAmzTargetCreateFirewallPolicy",
    "XAmzTargetCreateFirewallPolicyOrStr",
    "XAmzTargetCreateRuleGroup",
    "XAmzTargetCreateRuleGroupOrStr",
    "XAmzTargetCreateTlsInspectionConfiguration",
    "XAmzTargetCreateTlsInspectionConfigurationOrStr",
    "XAmzTargetDeleteContainerAssociation",
    "XAmzTargetDeleteContainerAssociationOrStr",
    "XAmzTargetDeleteFirewall",
    "XAmzTargetDeleteFirewallOrStr",
    "XAmzTargetDeleteFirewallPolicy",
    "XAmzTargetDeleteFirewallPolicyOrStr",
    "XAmzTargetDeleteFirewallPolicyV2",
    "XAmzTargetDeleteFirewallPolicyV2OrStr",
    "XAmzTargetDeleteNetworkFirewallTransitGatewayAttachment",
    "XAmzTargetDeleteNetworkFirewallTransitGatewayAttachmentOrStr",
    "XAmzTargetDeleteProxy",
    "XAmzTargetDeleteProxyConfiguration",
    "XAmzTargetDeleteProxyConfigurationOrStr",
    "XAmzTargetDeleteProxyOrStr",
    "XAmzTargetDeleteProxyRuleGroup",
    "XAmzTargetDeleteProxyRuleGroupOrStr",
    "XAmzTargetDeleteProxyRules",
    "XAmzTargetDeleteProxyRulesOrStr",
    "XAmzTargetDeleteResourcePolicy",
    "XAmzTargetDeleteResourcePolicyOrStr",
    "XAmzTargetDeleteRuleGroup",
    "XAmzTargetDeleteRuleGroupOrStr",
    "XAmzTargetDeleteTlsInspectionConfiguration",
    "XAmzTargetDeleteTlsInspectionConfigurationOrStr",
    "XAmzTargetDeleteVpcEndpointAssociation",
    "XAmzTargetDeleteVpcEndpointAssociationOrStr",
    "XAmzTargetDescribeContainerAssociation",
    "XAmzTargetDescribeContainerAssociationOrStr",
    "XAmzTargetDescribeFirewall",
    "XAmzTargetDescribeFirewallMetadata",
    "XAmzTargetDescribeFirewallMetadataOrStr",
    "XAmzTargetDescribeFirewallOrStr",
    "XAmzTargetDescribeFirewallPolicy",
    "XAmzTargetDescribeFirewallPolicyOrStr",
    "XAmzTargetDescribeFirewallPolicyV2",
    "XAmzTargetDescribeFirewallPolicyV2OrStr",
    "XAmzTargetDescribeFlowOperation",
    "XAmzTargetDescribeFlowOperationOrStr",
    "XAmzTargetDescribeLoggingConfiguration",
    "XAmzTargetDescribeLoggingConfigurationOrStr",
    "XAmzTargetDescribeProxy",
    "XAmzTargetDescribeProxyConfiguration",
    "XAmzTargetDescribeProxyConfigurationOrStr",
    "XAmzTargetDescribeProxyOrStr",
    "XAmzTargetDescribeProxyRule",
    "XAmzTargetDescribeProxyRuleGroup",
    "XAmzTargetDescribeProxyRuleGroupOrStr",
    "XAmzTargetDescribeProxyRuleOrStr",
    "XAmzTargetDescribeResourcePolicy",
    "XAmzTargetDescribeResourcePolicyOrStr",
    "XAmzTargetDescribeRuleGroup",
    "XAmzTargetDescribeRuleGroupMetadata",
    "XAmzTargetDescribeRuleGroupMetadataOrStr",
    "XAmzTargetDescribeRuleGroupOrStr",
    "XAmzTargetDescribeRuleGroupSummary",
    "XAmzTargetDescribeRuleGroupSummaryOrStr",
    "XAmzTargetDescribeTlsInspectionConfiguration",
    "XAmzTargetDescribeTlsInspectionConfigurationOrStr",
    "XAmzTargetDescribeVpcEndpointAssociation",
    "XAmzTargetDescribeVpcEndpointAssociationOrStr",
    "XAmzTargetDetachRuleGroupsFromProxyConfiguration",
    "XAmzTargetDetachRuleGroupsFromProxyConfigurationOrStr",
    "XAmzTargetDisassociateAvailabilityZones",
    "XAmzTargetDisassociateAvailabilityZonesOrStr",
    "XAmzTargetDisassociateSubnets",
    "XAmzTargetDisassociateSubnetsOrStr",
    "XAmzTargetGetAnalysisReportResults",
    "XAmzTargetGetAnalysisReportResultsOrStr",
    "XAmzTargetListAnalysisReports",
    "XAmzTargetListAnalysisReportsOrStr",
    "XAmzTargetListContainerAssociations",
    "XAmzTargetListContainerAssociationsOrStr",
    "XAmzTargetListFirewallPolicies",
    "XAmzTargetListFirewallPoliciesOrStr",
    "XAmzTargetListFirewallPoliciesV2",
    "XAmzTargetListFirewallPoliciesV2OrStr",
    "XAmzTargetListFirewalls",
    "XAmzTargetListFirewallsOrStr",
    "XAmzTargetListFlowOperationResults",
    "XAmzTargetListFlowOperationResultsOrStr",
    "XAmzTargetListFlowOperations",
    "XAmzTargetListFlowOperationsOrStr",
    "XAmzTargetListProxies",
    "XAmzTargetListProxiesOrStr",
    "XAmzTargetListProxyConfigurations",
    "XAmzTargetListProxyConfigurationsOrStr",
    "XAmzTargetListProxyRuleGroups",
    "XAmzTargetListProxyRuleGroupsOrStr",
    "XAmzTargetListRuleGroups",
    "XAmzTargetListRuleGroupsOrStr",
    "XAmzTargetListTagsForResource",
    "XAmzTargetListTagsForResourceOrStr",
    "XAmzTargetListTlsInspectionConfigurations",
    "XAmzTargetListTlsInspectionConfigurationsOrStr",
    "XAmzTargetListVpcEndpointAssociations",
    "XAmzTargetListVpcEndpointAssociationsOrStr",
    "XAmzTargetOrStr",
    "XAmzTargetPutResourcePolicy",
    "XAmzTargetPutResourcePolicyOrStr",
    "XAmzTargetRejectNetworkFirewallTransitGatewayAttachment",
    "XAmzTargetRejectNetworkFirewallTransitGatewayAttachmentOrStr",
    "XAmzTargetStartAnalysisReport",
    "XAmzTargetStartAnalysisReportOrStr",
    "XAmzTargetStartFlowCapture",
    "XAmzTargetStartFlowCaptureOrStr",
    "XAmzTargetStartFlowFlush",
    "XAmzTargetStartFlowFlushOrStr",
    "XAmzTargetTagResource",
    "XAmzTargetTagResourceOrStr",
    "XAmzTargetUntagResource",
    "XAmzTargetUntagResourceOrStr",
    "XAmzTargetUpdateAvailabilityZoneChangeProtection",
    "XAmzTargetUpdateAvailabilityZoneChangeProtectionOrStr",
    "XAmzTargetUpdateContainerAssociation",
    "XAmzTargetUpdateContainerAssociationOrStr",
    "XAmzTargetUpdateFirewallAnalysisSettings",
    "XAmzTargetUpdateFirewallAnalysisSettingsOrStr",
    "XAmzTargetUpdateFirewallDeleteProtection",
    "XAmzTargetUpdateFirewallDeleteProtectionOrStr",
    "XAmzTargetUpdateFirewallDescription",
    "XAmzTargetUpdateFirewallDescriptionOrStr",
    "XAmzTargetUpdateFirewallEncryptionConfiguration",
    "XAmzTargetUpdateFirewallEncryptionConfigurationOrStr",
    "XAmzTargetUpdateFirewallPolicy",
    "XAmzTargetUpdateFirewallPolicyChangeProtection",
    "XAmzTargetUpdateFirewallPolicyChangeProtectionOrStr",
    "XAmzTargetUpdateFirewallPolicyOrStr",
    "XAmzTargetUpdateFirewallPolicyV2",
    "XAmzTargetUpdateFirewallPolicyV2OrStr",
    "XAmzTargetUpdateLoggingConfiguration",
    "XAmzTargetUpdateLoggingConfigurationOrStr",
    "XAmzTargetUpdateProxy",
    "XAmzTargetUpdateProxyConfiguration",
    "XAmzTargetUpdateProxyConfigurationOrStr",
    "XAmzTargetUpdateProxyOrStr",
    "XAmzTargetUpdateProxyRule",
    "XAmzTargetUpdateProxyRuleGroupPriorities",
    "XAmzTargetUpdateProxyRuleGroupPrioritiesOrStr",
    "XAmzTargetUpdateProxyRuleOrStr",
    "XAmzTargetUpdateProxyRulePriorities",
    "XAmzTargetUpdateProxyRulePrioritiesOrStr",
    "XAmzTargetUpdateProxySettings",
    "XAmzTargetUpdateProxySettingsOrStr",
    "XAmzTargetUpdateRuleGroup",
    "XAmzTargetUpdateRuleGroupOrStr",
    "XAmzTargetUpdateSubnetChangeProtection",
    "XAmzTargetUpdateSubnetChangeProtectionOrStr",
    "XAmzTargetUpdateTlsInspectionConfiguration",
    "XAmzTargetUpdateTlsInspectionConfigurationOrStr",
]
