from . import enums
from .accept_network_firewall_transit_gateway_attachment_request import (
    AcceptNetworkFirewallTransitGatewayAttachmentRequest,
    AcceptNetworkFirewallTransitGatewayAttachmentRequestDict,
)
from .accept_network_firewall_transit_gateway_attachment_response import (
    AcceptNetworkFirewallTransitGatewayAttachmentResponse,
    AcceptNetworkFirewallTransitGatewayAttachmentResponseDict,
)
from .action_definition import ActionDefinition, ActionDefinitionDict
from .address import Address, AddressDict
from .analysis_report import AnalysisReport, AnalysisReportDict
from .analysis_result import AnalysisResult, AnalysisResultDict
from .analysis_type_report_result import AnalysisTypeReportResult, AnalysisTypeReportResultDict
from .associate_availability_zones_request import (
    AssociateAvailabilityZonesRequest,
    AssociateAvailabilityZonesRequestDict,
)
from .associate_availability_zones_response import (
    AssociateAvailabilityZonesResponse,
    AssociateAvailabilityZonesResponseDict,
)
from .associate_firewall_policy_request import AssociateFirewallPolicyRequest, AssociateFirewallPolicyRequestDict
from .associate_firewall_policy_response import AssociateFirewallPolicyResponse, AssociateFirewallPolicyResponseDict
from .associate_subnets_request import AssociateSubnetsRequest, AssociateSubnetsRequestDict
from .associate_subnets_response import AssociateSubnetsResponse, AssociateSubnetsResponseDict
from .attach_rule_groups_to_proxy_configuration_request import (
    AttachRuleGroupsToProxyConfigurationRequest,
    AttachRuleGroupsToProxyConfigurationRequestDict,
)
from .attach_rule_groups_to_proxy_configuration_response import (
    AttachRuleGroupsToProxyConfigurationResponse,
    AttachRuleGroupsToProxyConfigurationResponseDict,
)
from .attachment import Attachment, AttachmentDict
from .availability_zone_mapping import AvailabilityZoneMapping, AvailabilityZoneMappingDict
from .availability_zone_metadata import AvailabilityZoneMetadata, AvailabilityZoneMetadataDict
from .az_sync_state import AzSyncState, AzSyncStateDict
from .capacity_usage_summary import CapacityUsageSummary, CapacityUsageSummaryDict
from .check_certificate_revocation_status_actions import (
    CheckCertificateRevocationStatusActions,
    CheckCertificateRevocationStatusActionsDict,
)
from .cidr_summary import CidrSummary, CidrSummaryDict
from .container_association_summary import ContainerAssociationSummary, ContainerAssociationSummaryDict
from .container_attribute import ContainerAttribute, ContainerAttributeDict
from .container_monitoring_configuration import ContainerMonitoringConfiguration, ContainerMonitoringConfigurationDict
from .create_container_association_request import (
    CreateContainerAssociationRequest,
    CreateContainerAssociationRequestDict,
)
from .create_container_association_response import (
    CreateContainerAssociationResponse,
    CreateContainerAssociationResponseDict,
)
from .create_firewall_policy_request import CreateFirewallPolicyRequest, CreateFirewallPolicyRequestDict
from .create_firewall_policy_response import CreateFirewallPolicyResponse, CreateFirewallPolicyResponseDict
from .create_firewall_policy_v2_request import CreateFirewallPolicyV2Request, CreateFirewallPolicyV2RequestDict
from .create_firewall_policy_v2_response import CreateFirewallPolicyV2Response, CreateFirewallPolicyV2ResponseDict
from .create_firewall_request import CreateFirewallRequest, CreateFirewallRequestDict
from .create_firewall_response import CreateFirewallResponse, CreateFirewallResponseDict
from .create_proxy_configuration_request import CreateProxyConfigurationRequest, CreateProxyConfigurationRequestDict
from .create_proxy_configuration_response import CreateProxyConfigurationResponse, CreateProxyConfigurationResponseDict
from .create_proxy_request import CreateProxyRequest, CreateProxyRequestDict
from .create_proxy_response import CreateProxyResponse, CreateProxyResponseDict
from .create_proxy_rule import CreateProxyRule, CreateProxyRuleDict
from .create_proxy_rule_group_request import CreateProxyRuleGroupRequest, CreateProxyRuleGroupRequestDict
from .create_proxy_rule_group_response import CreateProxyRuleGroupResponse, CreateProxyRuleGroupResponseDict
from .create_proxy_rules_by_request_phase import CreateProxyRulesByRequestPhase, CreateProxyRulesByRequestPhaseDict
from .create_proxy_rules_request import CreateProxyRulesRequest, CreateProxyRulesRequestDict
from .create_proxy_rules_response import CreateProxyRulesResponse, CreateProxyRulesResponseDict
from .create_rule_group_request import CreateRuleGroupRequest, CreateRuleGroupRequestDict
from .create_rule_group_response import CreateRuleGroupResponse, CreateRuleGroupResponseDict
from .create_tls_inspection_configuration_request import (
    CreateTlsInspectionConfigurationRequest,
    CreateTlsInspectionConfigurationRequestDict,
)
from .create_tls_inspection_configuration_response import (
    CreateTlsInspectionConfigurationResponse,
    CreateTlsInspectionConfigurationResponseDict,
)
from .create_vpc_endpoint_association_request import (
    CreateVpcEndpointAssociationRequest,
    CreateVpcEndpointAssociationRequestDict,
)
from .create_vpc_endpoint_association_response import (
    CreateVpcEndpointAssociationResponse,
    CreateVpcEndpointAssociationResponseDict,
)
from .custom_action import CustomAction, CustomActionDict
from .delete_container_association_request import (
    DeleteContainerAssociationRequest,
    DeleteContainerAssociationRequestDict,
)
from .delete_container_association_response import (
    DeleteContainerAssociationResponse,
    DeleteContainerAssociationResponseDict,
)
from .delete_firewall_policy_request import DeleteFirewallPolicyRequest, DeleteFirewallPolicyRequestDict
from .delete_firewall_policy_response import DeleteFirewallPolicyResponse, DeleteFirewallPolicyResponseDict
from .delete_firewall_policy_v2_request import DeleteFirewallPolicyV2Request, DeleteFirewallPolicyV2RequestDict
from .delete_firewall_policy_v2_response import DeleteFirewallPolicyV2Response, DeleteFirewallPolicyV2ResponseDict
from .delete_firewall_request import DeleteFirewallRequest, DeleteFirewallRequestDict
from .delete_firewall_response import DeleteFirewallResponse, DeleteFirewallResponseDict
from .delete_network_firewall_transit_gateway_attachment_request import (
    DeleteNetworkFirewallTransitGatewayAttachmentRequest,
    DeleteNetworkFirewallTransitGatewayAttachmentRequestDict,
)
from .delete_network_firewall_transit_gateway_attachment_response import (
    DeleteNetworkFirewallTransitGatewayAttachmentResponse,
    DeleteNetworkFirewallTransitGatewayAttachmentResponseDict,
)
from .delete_proxy_configuration_request import DeleteProxyConfigurationRequest, DeleteProxyConfigurationRequestDict
from .delete_proxy_configuration_response import DeleteProxyConfigurationResponse, DeleteProxyConfigurationResponseDict
from .delete_proxy_request import DeleteProxyRequest, DeleteProxyRequestDict
from .delete_proxy_response import DeleteProxyResponse, DeleteProxyResponseDict
from .delete_proxy_rule_group_request import DeleteProxyRuleGroupRequest, DeleteProxyRuleGroupRequestDict
from .delete_proxy_rule_group_response import DeleteProxyRuleGroupResponse, DeleteProxyRuleGroupResponseDict
from .delete_proxy_rules_request import DeleteProxyRulesRequest, DeleteProxyRulesRequestDict
from .delete_proxy_rules_response import DeleteProxyRulesResponse, DeleteProxyRulesResponseDict
from .delete_resource_policy_request import DeleteResourcePolicyRequest, DeleteResourcePolicyRequestDict
from .delete_rule_group_request import DeleteRuleGroupRequest, DeleteRuleGroupRequestDict
from .delete_rule_group_response import DeleteRuleGroupResponse, DeleteRuleGroupResponseDict
from .delete_tls_inspection_configuration_request import (
    DeleteTlsInspectionConfigurationRequest,
    DeleteTlsInspectionConfigurationRequestDict,
)
from .delete_tls_inspection_configuration_response import (
    DeleteTlsInspectionConfigurationResponse,
    DeleteTlsInspectionConfigurationResponseDict,
)
from .delete_vpc_endpoint_association_request import (
    DeleteVpcEndpointAssociationRequest,
    DeleteVpcEndpointAssociationRequestDict,
)
from .delete_vpc_endpoint_association_response import (
    DeleteVpcEndpointAssociationResponse,
    DeleteVpcEndpointAssociationResponseDict,
)
from .describe_container_association_request import (
    DescribeContainerAssociationRequest,
    DescribeContainerAssociationRequestDict,
)
from .describe_container_association_response import (
    DescribeContainerAssociationResponse,
    DescribeContainerAssociationResponseDict,
)
from .describe_firewall_metadata_request import DescribeFirewallMetadataRequest, DescribeFirewallMetadataRequestDict
from .describe_firewall_metadata_response import DescribeFirewallMetadataResponse, DescribeFirewallMetadataResponseDict
from .describe_firewall_policy_request import DescribeFirewallPolicyRequest, DescribeFirewallPolicyRequestDict
from .describe_firewall_policy_response import DescribeFirewallPolicyResponse, DescribeFirewallPolicyResponseDict
from .describe_firewall_policy_v2_request import DescribeFirewallPolicyV2Request, DescribeFirewallPolicyV2RequestDict
from .describe_firewall_policy_v2_response import DescribeFirewallPolicyV2Response, DescribeFirewallPolicyV2ResponseDict
from .describe_firewall_request import DescribeFirewallRequest, DescribeFirewallRequestDict
from .describe_firewall_response import DescribeFirewallResponse, DescribeFirewallResponseDict
from .describe_flow_operation_request import DescribeFlowOperationRequest, DescribeFlowOperationRequestDict
from .describe_flow_operation_response import DescribeFlowOperationResponse, DescribeFlowOperationResponseDict
from .describe_logging_configuration_request import (
    DescribeLoggingConfigurationRequest,
    DescribeLoggingConfigurationRequestDict,
)
from .describe_logging_configuration_response import (
    DescribeLoggingConfigurationResponse,
    DescribeLoggingConfigurationResponseDict,
)
from .describe_proxy_configuration_request import (
    DescribeProxyConfigurationRequest,
    DescribeProxyConfigurationRequestDict,
)
from .describe_proxy_configuration_response import (
    DescribeProxyConfigurationResponse,
    DescribeProxyConfigurationResponseDict,
)
from .describe_proxy_request import DescribeProxyRequest, DescribeProxyRequestDict
from .describe_proxy_resource import DescribeProxyResource, DescribeProxyResourceDict
from .describe_proxy_response import DescribeProxyResponse, DescribeProxyResponseDict
from .describe_proxy_rule_group_request import DescribeProxyRuleGroupRequest, DescribeProxyRuleGroupRequestDict
from .describe_proxy_rule_group_response import DescribeProxyRuleGroupResponse, DescribeProxyRuleGroupResponseDict
from .describe_proxy_rule_request import DescribeProxyRuleRequest, DescribeProxyRuleRequestDict
from .describe_proxy_rule_response import DescribeProxyRuleResponse, DescribeProxyRuleResponseDict
from .describe_resource_policy_request import DescribeResourcePolicyRequest, DescribeResourcePolicyRequestDict
from .describe_resource_policy_response import DescribeResourcePolicyResponse, DescribeResourcePolicyResponseDict
from .describe_rule_group_metadata_request import DescribeRuleGroupMetadataRequest, DescribeRuleGroupMetadataRequestDict
from .describe_rule_group_metadata_response import (
    DescribeRuleGroupMetadataResponse,
    DescribeRuleGroupMetadataResponseDict,
)
from .describe_rule_group_request import DescribeRuleGroupRequest, DescribeRuleGroupRequestDict
from .describe_rule_group_response import DescribeRuleGroupResponse, DescribeRuleGroupResponseDict
from .describe_rule_group_summary_request import DescribeRuleGroupSummaryRequest, DescribeRuleGroupSummaryRequestDict
from .describe_rule_group_summary_response import DescribeRuleGroupSummaryResponse, DescribeRuleGroupSummaryResponseDict
from .describe_tls_inspection_configuration_request import (
    DescribeTlsInspectionConfigurationRequest,
    DescribeTlsInspectionConfigurationRequestDict,
)
from .describe_tls_inspection_configuration_response import (
    DescribeTlsInspectionConfigurationResponse,
    DescribeTlsInspectionConfigurationResponseDict,
)
from .describe_vpc_endpoint_association_request import (
    DescribeVpcEndpointAssociationRequest,
    DescribeVpcEndpointAssociationRequestDict,
)
from .describe_vpc_endpoint_association_response import (
    DescribeVpcEndpointAssociationResponse,
    DescribeVpcEndpointAssociationResponseDict,
)
from .detach_rule_groups_from_proxy_configuration_request import (
    DetachRuleGroupsFromProxyConfigurationRequest,
    DetachRuleGroupsFromProxyConfigurationRequestDict,
)
from .detach_rule_groups_from_proxy_configuration_response import (
    DetachRuleGroupsFromProxyConfigurationResponse,
    DetachRuleGroupsFromProxyConfigurationResponseDict,
)
from .dimension import Dimension, DimensionDict
from .disassociate_availability_zones_request import (
    DisassociateAvailabilityZonesRequest,
    DisassociateAvailabilityZonesRequestDict,
)
from .disassociate_availability_zones_response import (
    DisassociateAvailabilityZonesResponse,
    DisassociateAvailabilityZonesResponseDict,
)
from .disassociate_subnets_request import DisassociateSubnetsRequest, DisassociateSubnetsRequestDict
from .disassociate_subnets_response import DisassociateSubnetsResponse, DisassociateSubnetsResponseDict
from .encryption_configuration import EncryptionConfiguration, EncryptionConfigurationDict
from .firewall import Firewall, FirewallDict
from .firewall_metadata import FirewallMetadata, FirewallMetadataDict
from .firewall_policy import FirewallPolicy, FirewallPolicyDict
from .firewall_policy_error import FirewallPolicyError, FirewallPolicyErrorDict
from .firewall_policy_metadata import FirewallPolicyMetadata, FirewallPolicyMetadataDict
from .firewall_policy_response import FirewallPolicyResponse, FirewallPolicyResponseDict
from .firewall_policy_v2 import FirewallPolicyV2, FirewallPolicyV2Dict
from .firewall_policy_v2_metadata import FirewallPolicyV2Metadata, FirewallPolicyV2MetadataDict
from .firewall_policy_v2_response import FirewallPolicyV2Response, FirewallPolicyV2ResponseDict
from .firewall_rule import FirewallRule, FirewallRuleDict
from .firewall_rule_group import FirewallRuleGroup, FirewallRuleGroupDict
from .firewall_rule_group_entry import FirewallRuleGroupEntry, FirewallRuleGroupEntryDict
from .firewall_rules_source import FirewallRulesSource, FirewallRulesSourceDict
from .firewall_status import FirewallStatus, FirewallStatusDict
from .flow import Flow, FlowDict
from .flow_filter import FlowFilter, FlowFilterDict
from .flow_operation import FlowOperation, FlowOperationDict
from .flow_operation_metadata import FlowOperationMetadata, FlowOperationMetadataDict
from .flow_timeouts import FlowTimeouts, FlowTimeoutsDict
from .get_analysis_report_results_request import GetAnalysisReportResultsRequest, GetAnalysisReportResultsRequestDict
from .get_analysis_report_results_response import GetAnalysisReportResultsResponse, GetAnalysisReportResultsResponseDict
from .header import Header, HeaderDict
from .hits import Hits, HitsDict
from .insufficient_capacity_exception import InsufficientCapacityException, InsufficientCapacityExceptionDict
from .insufficient_capacity_exception_error import (
    InsufficientCapacityExceptionError,
    InsufficientCapacityExceptionErrorDict,
)
from .internal_server_error import InternalServerError, InternalServerErrorDict
from .internal_server_error_error import InternalServerErrorError, InternalServerErrorErrorDict
from .invalid_operation_exception import InvalidOperationException, InvalidOperationExceptionDict
from .invalid_operation_exception_error import InvalidOperationExceptionError, InvalidOperationExceptionErrorDict
from .invalid_request_exception import InvalidRequestException, InvalidRequestExceptionDict
from .invalid_request_exception_error import InvalidRequestExceptionError, InvalidRequestExceptionErrorDict
from .ip_set import IpSet, IpSetDict
from .ip_set_metadata import IpSetMetadata, IpSetMetadataDict
from .ip_set_reference import IpSetReference, IpSetReferenceDict
from .ips_rule_group import IpsRuleGroup, IpsRuleGroupDict
from .ips_rule_group_entry import IpsRuleGroupEntry, IpsRuleGroupEntryDict
from .ips_rule_group_override import IpsRuleGroupOverride, IpsRuleGroupOverrideDict
from .ips_rules_source import IpsRulesSource, IpsRulesSourceDict
from .list_analysis_reports_request import ListAnalysisReportsRequest, ListAnalysisReportsRequestDict
from .list_analysis_reports_response import ListAnalysisReportsResponse, ListAnalysisReportsResponseDict
from .list_container_associations_request import ListContainerAssociationsRequest, ListContainerAssociationsRequestDict
from .list_container_associations_response import (
    ListContainerAssociationsResponse,
    ListContainerAssociationsResponseDict,
)
from .list_firewall_policies_request import ListFirewallPoliciesRequest, ListFirewallPoliciesRequestDict
from .list_firewall_policies_response import ListFirewallPoliciesResponse, ListFirewallPoliciesResponseDict
from .list_firewall_policies_v2_request import ListFirewallPoliciesV2Request, ListFirewallPoliciesV2RequestDict
from .list_firewall_policies_v2_response import ListFirewallPoliciesV2Response, ListFirewallPoliciesV2ResponseDict
from .list_firewalls_request import ListFirewallsRequest, ListFirewallsRequestDict
from .list_firewalls_response import ListFirewallsResponse, ListFirewallsResponseDict
from .list_flow_operation_results_request import ListFlowOperationResultsRequest, ListFlowOperationResultsRequestDict
from .list_flow_operation_results_response import ListFlowOperationResultsResponse, ListFlowOperationResultsResponseDict
from .list_flow_operations_request import ListFlowOperationsRequest, ListFlowOperationsRequestDict
from .list_flow_operations_response import ListFlowOperationsResponse, ListFlowOperationsResponseDict
from .list_proxies_request import ListProxiesRequest, ListProxiesRequestDict
from .list_proxies_response import ListProxiesResponse, ListProxiesResponseDict
from .list_proxy_configurations_request import ListProxyConfigurationsRequest, ListProxyConfigurationsRequestDict
from .list_proxy_configurations_response import ListProxyConfigurationsResponse, ListProxyConfigurationsResponseDict
from .list_proxy_rule_groups_request import ListProxyRuleGroupsRequest, ListProxyRuleGroupsRequestDict
from .list_proxy_rule_groups_response import ListProxyRuleGroupsResponse, ListProxyRuleGroupsResponseDict
from .list_rule_groups_request import ListRuleGroupsRequest, ListRuleGroupsRequestDict
from .list_rule_groups_response import ListRuleGroupsResponse, ListRuleGroupsResponseDict
from .list_tags_for_resource_request import ListTagsForResourceRequest, ListTagsForResourceRequestDict
from .list_tags_for_resource_response import ListTagsForResourceResponse, ListTagsForResourceResponseDict
from .list_tls_inspection_configurations_request import (
    ListTlsInspectionConfigurationsRequest,
    ListTlsInspectionConfigurationsRequestDict,
)
from .list_tls_inspection_configurations_response import (
    ListTlsInspectionConfigurationsResponse,
    ListTlsInspectionConfigurationsResponseDict,
)
from .list_vpc_endpoint_associations_request import (
    ListVpcEndpointAssociationsRequest,
    ListVpcEndpointAssociationsRequestDict,
)
from .list_vpc_endpoint_associations_response import (
    ListVpcEndpointAssociationsResponse,
    ListVpcEndpointAssociationsResponseDict,
)
from .listener_property import ListenerProperty, ListenerPropertyDict
from .listener_property_request import ListenerPropertyRequest, ListenerPropertyRequestDict
from .log_destination_config import LogDestinationConfig, LogDestinationConfigDict
from .logging_configuration import LoggingConfiguration, LoggingConfigurationDict
from .match_attributes import MatchAttributes, MatchAttributesDict
from .nat_gateway_attachment import NatGatewayAttachment, NatGatewayAttachmentDict
from .nat_gateway_mapping import NatGatewayMapping, NatGatewayMappingDict
from .per_object_status import PerObjectStatus, PerObjectStatusDict
from .policy_variables import PolicyVariables, PolicyVariablesDict
from .port_range import PortRange, PortRangeDict
from .port_set import PortSet, PortSetDict
from .proxy import Proxy, ProxyDict
from .proxy_config_default_rule_phase_actions_request import (
    ProxyConfigDefaultRulePhaseActionsRequest,
    ProxyConfigDefaultRulePhaseActionsRequestDict,
)
from .proxy_config_rule_group import ProxyConfigRuleGroup, ProxyConfigRuleGroupDict
from .proxy_configuration import ProxyConfiguration, ProxyConfigurationDict
from .proxy_configuration_metadata import ProxyConfigurationMetadata, ProxyConfigurationMetadataDict
from .proxy_metadata import ProxyMetadata, ProxyMetadataDict
from .proxy_rule import ProxyRule, ProxyRuleDict
from .proxy_rule_condition import ProxyRuleCondition, ProxyRuleConditionDict
from .proxy_rule_group import ProxyRuleGroup, ProxyRuleGroupDict
from .proxy_rule_group_attachment import ProxyRuleGroupAttachment, ProxyRuleGroupAttachmentDict
from .proxy_rule_group_metadata import ProxyRuleGroupMetadata, ProxyRuleGroupMetadataDict
from .proxy_rule_group_priority import ProxyRuleGroupPriority, ProxyRuleGroupPriorityDict
from .proxy_rule_group_priority_result import ProxyRuleGroupPriorityResult, ProxyRuleGroupPriorityResultDict
from .proxy_rule_priority import ProxyRulePriority, ProxyRulePriorityDict
from .proxy_rules_by_request_phase import ProxyRulesByRequestPhase, ProxyRulesByRequestPhaseDict
from .proxy_settings import ProxySettings, ProxySettingsDict
from .publish_metric_action import PublishMetricAction, PublishMetricActionDict
from .put_resource_policy_request import PutResourcePolicyRequest, PutResourcePolicyRequestDict
from .reference_sets import ReferenceSets, ReferenceSetsDict
from .reject_network_firewall_transit_gateway_attachment_request import (
    RejectNetworkFirewallTransitGatewayAttachmentRequest,
    RejectNetworkFirewallTransitGatewayAttachmentRequestDict,
)
from .reject_network_firewall_transit_gateway_attachment_response import (
    RejectNetworkFirewallTransitGatewayAttachmentResponse,
    RejectNetworkFirewallTransitGatewayAttachmentResponseDict,
)
from .route53_resolved_ip_validation import Route53ResolvedIpValidation, Route53ResolvedIpValidationDict
from .rule_definition import RuleDefinition, RuleDefinitionDict
from .rule_group import RuleGroup, RuleGroupDict
from .rule_group_metadata import RuleGroupMetadata, RuleGroupMetadataDict
from .rule_group_response import RuleGroupResponse, RuleGroupResponseDict
from .rule_metadata import RuleMetadata, RuleMetadataDict
from .rule_option import RuleOption, RuleOptionDict
from .rule_summary import RuleSummary, RuleSummaryDict
from .rule_variables import RuleVariables, RuleVariablesDict
from .rules_source import RulesSource, RulesSourceDict
from .rules_source_list import RulesSourceList, RulesSourceListDict
from .server_certificate import ServerCertificate, ServerCertificateDict
from .server_certificate_configuration import ServerCertificateConfiguration, ServerCertificateConfigurationDict
from .server_certificate_scope import ServerCertificateScope, ServerCertificateScopeDict
from .source_metadata import SourceMetadata, SourceMetadataDict
from .start_analysis_report_request import StartAnalysisReportRequest, StartAnalysisReportRequestDict
from .start_analysis_report_response import StartAnalysisReportResponse, StartAnalysisReportResponseDict
from .start_flow_capture_request import StartFlowCaptureRequest, StartFlowCaptureRequestDict
from .start_flow_capture_response import StartFlowCaptureResponse, StartFlowCaptureResponseDict
from .start_flow_flush_request import StartFlowFlushRequest, StartFlowFlushRequestDict
from .start_flow_flush_response import StartFlowFlushResponse, StartFlowFlushResponseDict
from .stateful_engine_options import StatefulEngineOptions, StatefulEngineOptionsDict
from .stateful_engine_options_v2 import StatefulEngineOptionsV2, StatefulEngineOptionsV2Dict
from .stateful_rule import StatefulRule, StatefulRuleDict
from .stateful_rule_group_override import StatefulRuleGroupOverride, StatefulRuleGroupOverrideDict
from .stateful_rule_group_reference import StatefulRuleGroupReference, StatefulRuleGroupReferenceDict
from .stateful_rule_options import StatefulRuleOptions, StatefulRuleOptionsDict
from .stateless_rule import StatelessRule, StatelessRuleDict
from .stateless_rule_group_reference import StatelessRuleGroupReference, StatelessRuleGroupReferenceDict
from .stateless_rules_and_custom_actions import StatelessRulesAndCustomActions, StatelessRulesAndCustomActionsDict
from .subnet_mapping import SubnetMapping, SubnetMappingDict
from .summary import Summary, SummaryDict
from .summary_configuration import SummaryConfiguration, SummaryConfigurationDict
from .sync_state import SyncState, SyncStateDict
from .tag_model import TagModel, TagModelDict
from .tag_resource_request import TagResourceRequest, TagResourceRequestDict
from .tcp_flag_field import TcpFlagField, TcpFlagFieldDict
from .tls_certificate_data import TlsCertificateData, TlsCertificateDataDict
from .tls_inspection_configuration import TlsInspectionConfiguration, TlsInspectionConfigurationDict
from .tls_inspection_configuration_metadata import (
    TlsInspectionConfigurationMetadata,
    TlsInspectionConfigurationMetadataDict,
)
from .tls_inspection_configuration_response import (
    TlsInspectionConfigurationResponse,
    TlsInspectionConfigurationResponseDict,
)
from .tls_intercept_properties import TlsInterceptProperties, TlsInterceptPropertiesDict
from .tls_intercept_properties_request import TlsInterceptPropertiesRequest, TlsInterceptPropertiesRequestDict
from .transit_gateway_attachment_sync_state import (
    TransitGatewayAttachmentSyncState,
    TransitGatewayAttachmentSyncStateDict,
)
from .unique_sources import UniqueSources, UniqueSourcesDict
from .untag_resource_request import UntagResourceRequest, UntagResourceRequestDict
from .update_availability_zone_change_protection_request import (
    UpdateAvailabilityZoneChangeProtectionRequest,
    UpdateAvailabilityZoneChangeProtectionRequestDict,
)
from .update_availability_zone_change_protection_response import (
    UpdateAvailabilityZoneChangeProtectionResponse,
    UpdateAvailabilityZoneChangeProtectionResponseDict,
)
from .update_container_association_request import (
    UpdateContainerAssociationRequest,
    UpdateContainerAssociationRequestDict,
)
from .update_container_association_response import (
    UpdateContainerAssociationResponse,
    UpdateContainerAssociationResponseDict,
)
from .update_firewall_analysis_settings_request import (
    UpdateFirewallAnalysisSettingsRequest,
    UpdateFirewallAnalysisSettingsRequestDict,
)
from .update_firewall_analysis_settings_response import (
    UpdateFirewallAnalysisSettingsResponse,
    UpdateFirewallAnalysisSettingsResponseDict,
)
from .update_firewall_delete_protection_request import (
    UpdateFirewallDeleteProtectionRequest,
    UpdateFirewallDeleteProtectionRequestDict,
)
from .update_firewall_delete_protection_response import (
    UpdateFirewallDeleteProtectionResponse,
    UpdateFirewallDeleteProtectionResponseDict,
)
from .update_firewall_description_request import UpdateFirewallDescriptionRequest, UpdateFirewallDescriptionRequestDict
from .update_firewall_description_response import (
    UpdateFirewallDescriptionResponse,
    UpdateFirewallDescriptionResponseDict,
)
from .update_firewall_encryption_configuration_request import (
    UpdateFirewallEncryptionConfigurationRequest,
    UpdateFirewallEncryptionConfigurationRequestDict,
)
from .update_firewall_encryption_configuration_response import (
    UpdateFirewallEncryptionConfigurationResponse,
    UpdateFirewallEncryptionConfigurationResponseDict,
)
from .update_firewall_policy_change_protection_request import (
    UpdateFirewallPolicyChangeProtectionRequest,
    UpdateFirewallPolicyChangeProtectionRequestDict,
)
from .update_firewall_policy_change_protection_response import (
    UpdateFirewallPolicyChangeProtectionResponse,
    UpdateFirewallPolicyChangeProtectionResponseDict,
)
from .update_firewall_policy_request import UpdateFirewallPolicyRequest, UpdateFirewallPolicyRequestDict
from .update_firewall_policy_response import UpdateFirewallPolicyResponse, UpdateFirewallPolicyResponseDict
from .update_firewall_policy_v2_request import UpdateFirewallPolicyV2Request, UpdateFirewallPolicyV2RequestDict
from .update_firewall_policy_v2_response import UpdateFirewallPolicyV2Response, UpdateFirewallPolicyV2ResponseDict
from .update_logging_configuration_request import (
    UpdateLoggingConfigurationRequest,
    UpdateLoggingConfigurationRequestDict,
)
from .update_logging_configuration_response import (
    UpdateLoggingConfigurationResponse,
    UpdateLoggingConfigurationResponseDict,
)
from .update_proxy_configuration_request import UpdateProxyConfigurationRequest, UpdateProxyConfigurationRequestDict
from .update_proxy_configuration_response import UpdateProxyConfigurationResponse, UpdateProxyConfigurationResponseDict
from .update_proxy_request import UpdateProxyRequest, UpdateProxyRequestDict
from .update_proxy_response import UpdateProxyResponse, UpdateProxyResponseDict
from .update_proxy_rule_group_priorities_request import (
    UpdateProxyRuleGroupPrioritiesRequest,
    UpdateProxyRuleGroupPrioritiesRequestDict,
)
from .update_proxy_rule_group_priorities_response import (
    UpdateProxyRuleGroupPrioritiesResponse,
    UpdateProxyRuleGroupPrioritiesResponseDict,
)
from .update_proxy_rule_priorities_request import UpdateProxyRulePrioritiesRequest, UpdateProxyRulePrioritiesRequestDict
from .update_proxy_rule_priorities_response import (
    UpdateProxyRulePrioritiesResponse,
    UpdateProxyRulePrioritiesResponseDict,
)
from .update_proxy_rule_request import UpdateProxyRuleRequest, UpdateProxyRuleRequestDict
from .update_proxy_rule_response import UpdateProxyRuleResponse, UpdateProxyRuleResponseDict
from .update_proxy_settings_request import UpdateProxySettingsRequest, UpdateProxySettingsRequestDict
from .update_proxy_settings_response import UpdateProxySettingsResponse, UpdateProxySettingsResponseDict
from .update_rule_group_request import UpdateRuleGroupRequest, UpdateRuleGroupRequestDict
from .update_rule_group_response import UpdateRuleGroupResponse, UpdateRuleGroupResponseDict
from .update_subnet_change_protection_request import (
    UpdateSubnetChangeProtectionRequest,
    UpdateSubnetChangeProtectionRequestDict,
)
from .update_subnet_change_protection_response import (
    UpdateSubnetChangeProtectionResponse,
    UpdateSubnetChangeProtectionResponseDict,
)
from .update_tls_inspection_configuration_request import (
    UpdateTlsInspectionConfigurationRequest,
    UpdateTlsInspectionConfigurationRequestDict,
)
from .update_tls_inspection_configuration_response import (
    UpdateTlsInspectionConfigurationResponse,
    UpdateTlsInspectionConfigurationResponseDict,
)
from .vpc_endpoint import VpcEndpoint, VpcEndpointDict
from .vpc_endpoint_association import VpcEndpointAssociation, VpcEndpointAssociationDict
from .vpc_endpoint_association_metadata import VpcEndpointAssociationMetadata, VpcEndpointAssociationMetadataDict
from .vpc_endpoint_association_status import VpcEndpointAssociationStatus, VpcEndpointAssociationStatusDict

__all__ = [
    "enums",
    "AcceptNetworkFirewallTransitGatewayAttachmentRequest",
    "AcceptNetworkFirewallTransitGatewayAttachmentRequestDict",
    "AcceptNetworkFirewallTransitGatewayAttachmentResponse",
    "AcceptNetworkFirewallTransitGatewayAttachmentResponseDict",
    "ActionDefinition",
    "ActionDefinitionDict",
    "Address",
    "AddressDict",
    "AnalysisReport",
    "AnalysisReportDict",
    "AnalysisResult",
    "AnalysisResultDict",
    "AnalysisTypeReportResult",
    "AnalysisTypeReportResultDict",
    "AssociateAvailabilityZonesRequest",
    "AssociateAvailabilityZonesRequestDict",
    "AssociateAvailabilityZonesResponse",
    "AssociateAvailabilityZonesResponseDict",
    "AssociateFirewallPolicyRequest",
    "AssociateFirewallPolicyRequestDict",
    "AssociateFirewallPolicyResponse",
    "AssociateFirewallPolicyResponseDict",
    "AssociateSubnetsRequest",
    "AssociateSubnetsRequestDict",
    "AssociateSubnetsResponse",
    "AssociateSubnetsResponseDict",
    "AttachRuleGroupsToProxyConfigurationRequest",
    "AttachRuleGroupsToProxyConfigurationRequestDict",
    "AttachRuleGroupsToProxyConfigurationResponse",
    "AttachRuleGroupsToProxyConfigurationResponseDict",
    "Attachment",
    "AttachmentDict",
    "AvailabilityZoneMapping",
    "AvailabilityZoneMappingDict",
    "AvailabilityZoneMetadata",
    "AvailabilityZoneMetadataDict",
    "AzSyncState",
    "AzSyncStateDict",
    "CapacityUsageSummary",
    "CapacityUsageSummaryDict",
    "CheckCertificateRevocationStatusActions",
    "CheckCertificateRevocationStatusActionsDict",
    "CidrSummary",
    "CidrSummaryDict",
    "ContainerAssociationSummary",
    "ContainerAssociationSummaryDict",
    "ContainerAttribute",
    "ContainerAttributeDict",
    "ContainerMonitoringConfiguration",
    "ContainerMonitoringConfigurationDict",
    "CreateContainerAssociationRequest",
    "CreateContainerAssociationRequestDict",
    "CreateContainerAssociationResponse",
    "CreateContainerAssociationResponseDict",
    "CreateFirewallPolicyRequest",
    "CreateFirewallPolicyRequestDict",
    "CreateFirewallPolicyResponse",
    "CreateFirewallPolicyResponseDict",
    "CreateFirewallPolicyV2Request",
    "CreateFirewallPolicyV2RequestDict",
    "CreateFirewallPolicyV2Response",
    "CreateFirewallPolicyV2ResponseDict",
    "CreateFirewallRequest",
    "CreateFirewallRequestDict",
    "CreateFirewallResponse",
    "CreateFirewallResponseDict",
    "CreateProxyConfigurationRequest",
    "CreateProxyConfigurationRequestDict",
    "CreateProxyConfigurationResponse",
    "CreateProxyConfigurationResponseDict",
    "CreateProxyRequest",
    "CreateProxyRequestDict",
    "CreateProxyResponse",
    "CreateProxyResponseDict",
    "CreateProxyRule",
    "CreateProxyRuleDict",
    "CreateProxyRuleGroupRequest",
    "CreateProxyRuleGroupRequestDict",
    "CreateProxyRuleGroupResponse",
    "CreateProxyRuleGroupResponseDict",
    "CreateProxyRulesByRequestPhase",
    "CreateProxyRulesByRequestPhaseDict",
    "CreateProxyRulesRequest",
    "CreateProxyRulesRequestDict",
    "CreateProxyRulesResponse",
    "CreateProxyRulesResponseDict",
    "CreateRuleGroupRequest",
    "CreateRuleGroupRequestDict",
    "CreateRuleGroupResponse",
    "CreateRuleGroupResponseDict",
    "CreateTlsInspectionConfigurationRequest",
    "CreateTlsInspectionConfigurationRequestDict",
    "CreateTlsInspectionConfigurationResponse",
    "CreateTlsInspectionConfigurationResponseDict",
    "CreateVpcEndpointAssociationRequest",
    "CreateVpcEndpointAssociationRequestDict",
    "CreateVpcEndpointAssociationResponse",
    "CreateVpcEndpointAssociationResponseDict",
    "CustomAction",
    "CustomActionDict",
    "DeleteContainerAssociationRequest",
    "DeleteContainerAssociationRequestDict",
    "DeleteContainerAssociationResponse",
    "DeleteContainerAssociationResponseDict",
    "DeleteFirewallPolicyRequest",
    "DeleteFirewallPolicyRequestDict",
    "DeleteFirewallPolicyResponse",
    "DeleteFirewallPolicyResponseDict",
    "DeleteFirewallPolicyV2Request",
    "DeleteFirewallPolicyV2RequestDict",
    "DeleteFirewallPolicyV2Response",
    "DeleteFirewallPolicyV2ResponseDict",
    "DeleteFirewallRequest",
    "DeleteFirewallRequestDict",
    "DeleteFirewallResponse",
    "DeleteFirewallResponseDict",
    "DeleteNetworkFirewallTransitGatewayAttachmentRequest",
    "DeleteNetworkFirewallTransitGatewayAttachmentRequestDict",
    "DeleteNetworkFirewallTransitGatewayAttachmentResponse",
    "DeleteNetworkFirewallTransitGatewayAttachmentResponseDict",
    "DeleteProxyConfigurationRequest",
    "DeleteProxyConfigurationRequestDict",
    "DeleteProxyConfigurationResponse",
    "DeleteProxyConfigurationResponseDict",
    "DeleteProxyRequest",
    "DeleteProxyRequestDict",
    "DeleteProxyResponse",
    "DeleteProxyResponseDict",
    "DeleteProxyRuleGroupRequest",
    "DeleteProxyRuleGroupRequestDict",
    "DeleteProxyRuleGroupResponse",
    "DeleteProxyRuleGroupResponseDict",
    "DeleteProxyRulesRequest",
    "DeleteProxyRulesRequestDict",
    "DeleteProxyRulesResponse",
    "DeleteProxyRulesResponseDict",
    "DeleteResourcePolicyRequest",
    "DeleteResourcePolicyRequestDict",
    "DeleteRuleGroupRequest",
    "DeleteRuleGroupRequestDict",
    "DeleteRuleGroupResponse",
    "DeleteRuleGroupResponseDict",
    "DeleteTlsInspectionConfigurationRequest",
    "DeleteTlsInspectionConfigurationRequestDict",
    "DeleteTlsInspectionConfigurationResponse",
    "DeleteTlsInspectionConfigurationResponseDict",
    "DeleteVpcEndpointAssociationRequest",
    "DeleteVpcEndpointAssociationRequestDict",
    "DeleteVpcEndpointAssociationResponse",
    "DeleteVpcEndpointAssociationResponseDict",
    "DescribeContainerAssociationRequest",
    "DescribeContainerAssociationRequestDict",
    "DescribeContainerAssociationResponse",
    "DescribeContainerAssociationResponseDict",
    "DescribeFirewallMetadataRequest",
    "DescribeFirewallMetadataRequestDict",
    "DescribeFirewallMetadataResponse",
    "DescribeFirewallMetadataResponseDict",
    "DescribeFirewallPolicyRequest",
    "DescribeFirewallPolicyRequestDict",
    "DescribeFirewallPolicyResponse",
    "DescribeFirewallPolicyResponseDict",
    "DescribeFirewallPolicyV2Request",
    "DescribeFirewallPolicyV2RequestDict",
    "DescribeFirewallPolicyV2Response",
    "DescribeFirewallPolicyV2ResponseDict",
    "DescribeFirewallRequest",
    "DescribeFirewallRequestDict",
    "DescribeFirewallResponse",
    "DescribeFirewallResponseDict",
    "DescribeFlowOperationRequest",
    "DescribeFlowOperationRequestDict",
    "DescribeFlowOperationResponse",
    "DescribeFlowOperationResponseDict",
    "DescribeLoggingConfigurationRequest",
    "DescribeLoggingConfigurationRequestDict",
    "DescribeLoggingConfigurationResponse",
    "DescribeLoggingConfigurationResponseDict",
    "DescribeProxyConfigurationRequest",
    "DescribeProxyConfigurationRequestDict",
    "DescribeProxyConfigurationResponse",
    "DescribeProxyConfigurationResponseDict",
    "DescribeProxyRequest",
    "DescribeProxyRequestDict",
    "DescribeProxyResource",
    "DescribeProxyResourceDict",
    "DescribeProxyResponse",
    "DescribeProxyResponseDict",
    "DescribeProxyRuleGroupRequest",
    "DescribeProxyRuleGroupRequestDict",
    "DescribeProxyRuleGroupResponse",
    "DescribeProxyRuleGroupResponseDict",
    "DescribeProxyRuleRequest",
    "DescribeProxyRuleRequestDict",
    "DescribeProxyRuleResponse",
    "DescribeProxyRuleResponseDict",
    "DescribeResourcePolicyRequest",
    "DescribeResourcePolicyRequestDict",
    "DescribeResourcePolicyResponse",
    "DescribeResourcePolicyResponseDict",
    "DescribeRuleGroupMetadataRequest",
    "DescribeRuleGroupMetadataRequestDict",
    "DescribeRuleGroupMetadataResponse",
    "DescribeRuleGroupMetadataResponseDict",
    "DescribeRuleGroupRequest",
    "DescribeRuleGroupRequestDict",
    "DescribeRuleGroupResponse",
    "DescribeRuleGroupResponseDict",
    "DescribeRuleGroupSummaryRequest",
    "DescribeRuleGroupSummaryRequestDict",
    "DescribeRuleGroupSummaryResponse",
    "DescribeRuleGroupSummaryResponseDict",
    "DescribeTlsInspectionConfigurationRequest",
    "DescribeTlsInspectionConfigurationRequestDict",
    "DescribeTlsInspectionConfigurationResponse",
    "DescribeTlsInspectionConfigurationResponseDict",
    "DescribeVpcEndpointAssociationRequest",
    "DescribeVpcEndpointAssociationRequestDict",
    "DescribeVpcEndpointAssociationResponse",
    "DescribeVpcEndpointAssociationResponseDict",
    "DetachRuleGroupsFromProxyConfigurationRequest",
    "DetachRuleGroupsFromProxyConfigurationRequestDict",
    "DetachRuleGroupsFromProxyConfigurationResponse",
    "DetachRuleGroupsFromProxyConfigurationResponseDict",
    "Dimension",
    "DimensionDict",
    "DisassociateAvailabilityZonesRequest",
    "DisassociateAvailabilityZonesRequestDict",
    "DisassociateAvailabilityZonesResponse",
    "DisassociateAvailabilityZonesResponseDict",
    "DisassociateSubnetsRequest",
    "DisassociateSubnetsRequestDict",
    "DisassociateSubnetsResponse",
    "DisassociateSubnetsResponseDict",
    "EncryptionConfiguration",
    "EncryptionConfigurationDict",
    "Firewall",
    "FirewallDict",
    "FirewallMetadata",
    "FirewallMetadataDict",
    "FirewallPolicy",
    "FirewallPolicyDict",
    "FirewallPolicyError",
    "FirewallPolicyErrorDict",
    "FirewallPolicyMetadata",
    "FirewallPolicyMetadataDict",
    "FirewallPolicyResponse",
    "FirewallPolicyResponseDict",
    "FirewallPolicyV2",
    "FirewallPolicyV2Dict",
    "FirewallPolicyV2Metadata",
    "FirewallPolicyV2MetadataDict",
    "FirewallPolicyV2Response",
    "FirewallPolicyV2ResponseDict",
    "FirewallRule",
    "FirewallRuleDict",
    "FirewallRuleGroup",
    "FirewallRuleGroupDict",
    "FirewallRuleGroupEntry",
    "FirewallRuleGroupEntryDict",
    "FirewallRulesSource",
    "FirewallRulesSourceDict",
    "FirewallStatus",
    "FirewallStatusDict",
    "Flow",
    "FlowDict",
    "FlowFilter",
    "FlowFilterDict",
    "FlowOperation",
    "FlowOperationDict",
    "FlowOperationMetadata",
    "FlowOperationMetadataDict",
    "FlowTimeouts",
    "FlowTimeoutsDict",
    "GetAnalysisReportResultsRequest",
    "GetAnalysisReportResultsRequestDict",
    "GetAnalysisReportResultsResponse",
    "GetAnalysisReportResultsResponseDict",
    "Header",
    "HeaderDict",
    "Hits",
    "HitsDict",
    "InsufficientCapacityException",
    "InsufficientCapacityExceptionDict",
    "InsufficientCapacityExceptionError",
    "InsufficientCapacityExceptionErrorDict",
    "InternalServerError",
    "InternalServerErrorDict",
    "InternalServerErrorError",
    "InternalServerErrorErrorDict",
    "InvalidOperationException",
    "InvalidOperationExceptionDict",
    "InvalidOperationExceptionError",
    "InvalidOperationExceptionErrorDict",
    "InvalidRequestException",
    "InvalidRequestExceptionDict",
    "InvalidRequestExceptionError",
    "InvalidRequestExceptionErrorDict",
    "IpSet",
    "IpSetDict",
    "IpSetMetadata",
    "IpSetMetadataDict",
    "IpSetReference",
    "IpSetReferenceDict",
    "IpsRuleGroup",
    "IpsRuleGroupDict",
    "IpsRuleGroupEntry",
    "IpsRuleGroupEntryDict",
    "IpsRuleGroupOverride",
    "IpsRuleGroupOverrideDict",
    "IpsRulesSource",
    "IpsRulesSourceDict",
    "ListAnalysisReportsRequest",
    "ListAnalysisReportsRequestDict",
    "ListAnalysisReportsResponse",
    "ListAnalysisReportsResponseDict",
    "ListContainerAssociationsRequest",
    "ListContainerAssociationsRequestDict",
    "ListContainerAssociationsResponse",
    "ListContainerAssociationsResponseDict",
    "ListFirewallPoliciesRequest",
    "ListFirewallPoliciesRequestDict",
    "ListFirewallPoliciesResponse",
    "ListFirewallPoliciesResponseDict",
    "ListFirewallPoliciesV2Request",
    "ListFirewallPoliciesV2RequestDict",
    "ListFirewallPoliciesV2Response",
    "ListFirewallPoliciesV2ResponseDict",
    "ListFirewallsRequest",
    "ListFirewallsRequestDict",
    "ListFirewallsResponse",
    "ListFirewallsResponseDict",
    "ListFlowOperationResultsRequest",
    "ListFlowOperationResultsRequestDict",
    "ListFlowOperationResultsResponse",
    "ListFlowOperationResultsResponseDict",
    "ListFlowOperationsRequest",
    "ListFlowOperationsRequestDict",
    "ListFlowOperationsResponse",
    "ListFlowOperationsResponseDict",
    "ListProxiesRequest",
    "ListProxiesRequestDict",
    "ListProxiesResponse",
    "ListProxiesResponseDict",
    "ListProxyConfigurationsRequest",
    "ListProxyConfigurationsRequestDict",
    "ListProxyConfigurationsResponse",
    "ListProxyConfigurationsResponseDict",
    "ListProxyRuleGroupsRequest",
    "ListProxyRuleGroupsRequestDict",
    "ListProxyRuleGroupsResponse",
    "ListProxyRuleGroupsResponseDict",
    "ListRuleGroupsRequest",
    "ListRuleGroupsRequestDict",
    "ListRuleGroupsResponse",
    "ListRuleGroupsResponseDict",
    "ListTagsForResourceRequest",
    "ListTagsForResourceRequestDict",
    "ListTagsForResourceResponse",
    "ListTagsForResourceResponseDict",
    "ListTlsInspectionConfigurationsRequest",
    "ListTlsInspectionConfigurationsRequestDict",
    "ListTlsInspectionConfigurationsResponse",
    "ListTlsInspectionConfigurationsResponseDict",
    "ListVpcEndpointAssociationsRequest",
    "ListVpcEndpointAssociationsRequestDict",
    "ListVpcEndpointAssociationsResponse",
    "ListVpcEndpointAssociationsResponseDict",
    "ListenerProperty",
    "ListenerPropertyDict",
    "ListenerPropertyRequest",
    "ListenerPropertyRequestDict",
    "LogDestinationConfig",
    "LogDestinationConfigDict",
    "LoggingConfiguration",
    "LoggingConfigurationDict",
    "MatchAttributes",
    "MatchAttributesDict",
    "NatGatewayAttachment",
    "NatGatewayAttachmentDict",
    "NatGatewayMapping",
    "NatGatewayMappingDict",
    "PerObjectStatus",
    "PerObjectStatusDict",
    "PolicyVariables",
    "PolicyVariablesDict",
    "PortRange",
    "PortRangeDict",
    "PortSet",
    "PortSetDict",
    "Proxy",
    "ProxyConfigDefaultRulePhaseActionsRequest",
    "ProxyConfigDefaultRulePhaseActionsRequestDict",
    "ProxyConfigRuleGroup",
    "ProxyConfigRuleGroupDict",
    "ProxyConfiguration",
    "ProxyConfigurationDict",
    "ProxyConfigurationMetadata",
    "ProxyConfigurationMetadataDict",
    "ProxyDict",
    "ProxyMetadata",
    "ProxyMetadataDict",
    "ProxyRule",
    "ProxyRuleCondition",
    "ProxyRuleConditionDict",
    "ProxyRuleDict",
    "ProxyRuleGroup",
    "ProxyRuleGroupAttachment",
    "ProxyRuleGroupAttachmentDict",
    "ProxyRuleGroupDict",
    "ProxyRuleGroupMetadata",
    "ProxyRuleGroupMetadataDict",
    "ProxyRuleGroupPriority",
    "ProxyRuleGroupPriorityDict",
    "ProxyRuleGroupPriorityResult",
    "ProxyRuleGroupPriorityResultDict",
    "ProxyRulePriority",
    "ProxyRulePriorityDict",
    "ProxyRulesByRequestPhase",
    "ProxyRulesByRequestPhaseDict",
    "ProxySettings",
    "ProxySettingsDict",
    "PublishMetricAction",
    "PublishMetricActionDict",
    "PutResourcePolicyRequest",
    "PutResourcePolicyRequestDict",
    "ReferenceSets",
    "ReferenceSetsDict",
    "RejectNetworkFirewallTransitGatewayAttachmentRequest",
    "RejectNetworkFirewallTransitGatewayAttachmentRequestDict",
    "RejectNetworkFirewallTransitGatewayAttachmentResponse",
    "RejectNetworkFirewallTransitGatewayAttachmentResponseDict",
    "Route53ResolvedIpValidation",
    "Route53ResolvedIpValidationDict",
    "RuleDefinition",
    "RuleDefinitionDict",
    "RuleGroup",
    "RuleGroupDict",
    "RuleGroupMetadata",
    "RuleGroupMetadataDict",
    "RuleGroupResponse",
    "RuleGroupResponseDict",
    "RuleMetadata",
    "RuleMetadataDict",
    "RuleOption",
    "RuleOptionDict",
    "RuleSummary",
    "RuleSummaryDict",
    "RuleVariables",
    "RuleVariablesDict",
    "RulesSource",
    "RulesSourceDict",
    "RulesSourceList",
    "RulesSourceListDict",
    "ServerCertificate",
    "ServerCertificateConfiguration",
    "ServerCertificateConfigurationDict",
    "ServerCertificateDict",
    "ServerCertificateScope",
    "ServerCertificateScopeDict",
    "SourceMetadata",
    "SourceMetadataDict",
    "StartAnalysisReportRequest",
    "StartAnalysisReportRequestDict",
    "StartAnalysisReportResponse",
    "StartAnalysisReportResponseDict",
    "StartFlowCaptureRequest",
    "StartFlowCaptureRequestDict",
    "StartFlowCaptureResponse",
    "StartFlowCaptureResponseDict",
    "StartFlowFlushRequest",
    "StartFlowFlushRequestDict",
    "StartFlowFlushResponse",
    "StartFlowFlushResponseDict",
    "StatefulEngineOptions",
    "StatefulEngineOptionsDict",
    "StatefulEngineOptionsV2",
    "StatefulEngineOptionsV2Dict",
    "StatefulRule",
    "StatefulRuleDict",
    "StatefulRuleGroupOverride",
    "StatefulRuleGroupOverrideDict",
    "StatefulRuleGroupReference",
    "StatefulRuleGroupReferenceDict",
    "StatefulRuleOptions",
    "StatefulRuleOptionsDict",
    "StatelessRule",
    "StatelessRuleDict",
    "StatelessRuleGroupReference",
    "StatelessRuleGroupReferenceDict",
    "StatelessRulesAndCustomActions",
    "StatelessRulesAndCustomActionsDict",
    "SubnetMapping",
    "SubnetMappingDict",
    "Summary",
    "SummaryConfiguration",
    "SummaryConfigurationDict",
    "SummaryDict",
    "SyncState",
    "SyncStateDict",
    "TagModel",
    "TagModelDict",
    "TagResourceRequest",
    "TagResourceRequestDict",
    "TcpFlagField",
    "TcpFlagFieldDict",
    "TlsCertificateData",
    "TlsCertificateDataDict",
    "TlsInspectionConfiguration",
    "TlsInspectionConfigurationDict",
    "TlsInspectionConfigurationMetadata",
    "TlsInspectionConfigurationMetadataDict",
    "TlsInspectionConfigurationResponse",
    "TlsInspectionConfigurationResponseDict",
    "TlsInterceptProperties",
    "TlsInterceptPropertiesDict",
    "TlsInterceptPropertiesRequest",
    "TlsInterceptPropertiesRequestDict",
    "TransitGatewayAttachmentSyncState",
    "TransitGatewayAttachmentSyncStateDict",
    "UniqueSources",
    "UniqueSourcesDict",
    "UntagResourceRequest",
    "UntagResourceRequestDict",
    "UpdateAvailabilityZoneChangeProtectionRequest",
    "UpdateAvailabilityZoneChangeProtectionRequestDict",
    "UpdateAvailabilityZoneChangeProtectionResponse",
    "UpdateAvailabilityZoneChangeProtectionResponseDict",
    "UpdateContainerAssociationRequest",
    "UpdateContainerAssociationRequestDict",
    "UpdateContainerAssociationResponse",
    "UpdateContainerAssociationResponseDict",
    "UpdateFirewallAnalysisSettingsRequest",
    "UpdateFirewallAnalysisSettingsRequestDict",
    "UpdateFirewallAnalysisSettingsResponse",
    "UpdateFirewallAnalysisSettingsResponseDict",
    "UpdateFirewallDeleteProtectionRequest",
    "UpdateFirewallDeleteProtectionRequestDict",
    "UpdateFirewallDeleteProtectionResponse",
    "UpdateFirewallDeleteProtectionResponseDict",
    "UpdateFirewallDescriptionRequest",
    "UpdateFirewallDescriptionRequestDict",
    "UpdateFirewallDescriptionResponse",
    "UpdateFirewallDescriptionResponseDict",
    "UpdateFirewallEncryptionConfigurationRequest",
    "UpdateFirewallEncryptionConfigurationRequestDict",
    "UpdateFirewallEncryptionConfigurationResponse",
    "UpdateFirewallEncryptionConfigurationResponseDict",
    "UpdateFirewallPolicyChangeProtectionRequest",
    "UpdateFirewallPolicyChangeProtectionRequestDict",
    "UpdateFirewallPolicyChangeProtectionResponse",
    "UpdateFirewallPolicyChangeProtectionResponseDict",
    "UpdateFirewallPolicyRequest",
    "UpdateFirewallPolicyRequestDict",
    "UpdateFirewallPolicyResponse",
    "UpdateFirewallPolicyResponseDict",
    "UpdateFirewallPolicyV2Request",
    "UpdateFirewallPolicyV2RequestDict",
    "UpdateFirewallPolicyV2Response",
    "UpdateFirewallPolicyV2ResponseDict",
    "UpdateLoggingConfigurationRequest",
    "UpdateLoggingConfigurationRequestDict",
    "UpdateLoggingConfigurationResponse",
    "UpdateLoggingConfigurationResponseDict",
    "UpdateProxyConfigurationRequest",
    "UpdateProxyConfigurationRequestDict",
    "UpdateProxyConfigurationResponse",
    "UpdateProxyConfigurationResponseDict",
    "UpdateProxyRequest",
    "UpdateProxyRequestDict",
    "UpdateProxyResponse",
    "UpdateProxyResponseDict",
    "UpdateProxyRuleGroupPrioritiesRequest",
    "UpdateProxyRuleGroupPrioritiesRequestDict",
    "UpdateProxyRuleGroupPrioritiesResponse",
    "UpdateProxyRuleGroupPrioritiesResponseDict",
    "UpdateProxyRulePrioritiesRequest",
    "UpdateProxyRulePrioritiesRequestDict",
    "UpdateProxyRulePrioritiesResponse",
    "UpdateProxyRulePrioritiesResponseDict",
    "UpdateProxyRuleRequest",
    "UpdateProxyRuleRequestDict",
    "UpdateProxyRuleResponse",
    "UpdateProxyRuleResponseDict",
    "UpdateProxySettingsRequest",
    "UpdateProxySettingsRequestDict",
    "UpdateProxySettingsResponse",
    "UpdateProxySettingsResponseDict",
    "UpdateRuleGroupRequest",
    "UpdateRuleGroupRequestDict",
    "UpdateRuleGroupResponse",
    "UpdateRuleGroupResponseDict",
    "UpdateSubnetChangeProtectionRequest",
    "UpdateSubnetChangeProtectionRequestDict",
    "UpdateSubnetChangeProtectionResponse",
    "UpdateSubnetChangeProtectionResponseDict",
    "UpdateTlsInspectionConfigurationRequest",
    "UpdateTlsInspectionConfigurationRequestDict",
    "UpdateTlsInspectionConfigurationResponse",
    "UpdateTlsInspectionConfigurationResponseDict",
    "VpcEndpoint",
    "VpcEndpointAssociation",
    "VpcEndpointAssociationDict",
    "VpcEndpointAssociationMetadata",
    "VpcEndpointAssociationMetadataDict",
    "VpcEndpointAssociationStatus",
    "VpcEndpointAssociationStatusDict",
    "VpcEndpointDict",
]
