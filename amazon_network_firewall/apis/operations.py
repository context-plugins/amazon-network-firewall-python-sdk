from __future__ import annotations

from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_empty_response,
    empty_response,
    param,
    unwrap,
)
from ..errors.associate_availability_zones_error import (
    AssociateAvailabilityZonesErrorBody,
    associate_availability_zones_error_mapper,
)
from ..errors.attach_rule_groups_to_proxy_configuration_error import (
    AttachRuleGroupsToProxyConfigurationErrorBody,
    attach_rule_groups_to_proxy_configuration_error_mapper,
)
from ..errors.describe_firewall_metadata_error import (
    DescribeFirewallMetadataErrorBody,
    describe_firewall_metadata_error_mapper,
)
from ..errors.describe_flow_operation_error import DescribeFlowOperationErrorBody, describe_flow_operation_error_mapper
from ..errors.describe_rule_group_summary_error import (
    DescribeRuleGroupSummaryErrorBody,
    describe_rule_group_summary_error_mapper,
)
from ..errors.detach_rule_groups_from_proxy_configuration_error import (
    DetachRuleGroupsFromProxyConfigurationErrorBody,
    detach_rule_groups_from_proxy_configuration_error_mapper,
)
from ..errors.disassociate_availability_zones_error import (
    DisassociateAvailabilityZonesErrorBody,
    disassociate_availability_zones_error_mapper,
)
from ..errors.get_analysis_report_results_error import (
    GetAnalysisReportResultsErrorBody,
    get_analysis_report_results_error_mapper,
)
from ..errors.list_analysis_reports_error import ListAnalysisReportsErrorBody, list_analysis_reports_error_mapper
from ..errors.list_firewall_policies_v2_error import (
    ListFirewallPoliciesV2ErrorBody,
    list_firewall_policies_v2_error_mapper,
)
from ..errors.list_flow_operation_results_error import (
    ListFlowOperationResultsErrorBody,
    list_flow_operation_results_error_mapper,
)
from ..errors.list_flow_operations_error import ListFlowOperationsErrorBody, list_flow_operations_error_mapper
from ..errors.start_analysis_report_error import StartAnalysisReportErrorBody, start_analysis_report_error_mapper
from ..errors.start_flow_capture_error import StartFlowCaptureErrorBody, start_flow_capture_error_mapper
from ..errors.start_flow_flush_error import StartFlowFlushErrorBody, start_flow_flush_error_mapper
from ..errors.update_availability_zone_change_protection_error import (
    UpdateAvailabilityZoneChangeProtectionErrorBody,
    update_availability_zone_change_protection_error_mapper,
)
from ..errors.update_firewall_analysis_settings_error import (
    UpdateFirewallAnalysisSettingsErrorBody,
    update_firewall_analysis_settings_error_mapper,
)
from ..errors.update_proxy_rule_group_priorities_error import (
    UpdateProxyRuleGroupPrioritiesErrorBody,
    update_proxy_rule_group_priorities_error_mapper,
)
from ..errors.update_proxy_rule_priorities_error import (
    UpdateProxyRulePrioritiesErrorBody,
    update_proxy_rule_priorities_error_mapper,
)
from ..errors.update_proxy_settings_error import UpdateProxySettingsErrorBody, update_proxy_settings_error_mapper
from ..models.enums.x_amz_target_attach_rule_groups_to_proxy_configuration import (
    XAmzTargetAttachRuleGroupsToProxyConfigurationOrStr,
)
from ..models.enums.x_amz_target_aws_network_firewall_operations_api import (
    XAmzTargetAwsNetworkFirewallOperationsApiOrStr,
)
from ..models.enums.x_amz_target_describe_firewall_metadata import XAmzTargetDescribeFirewallMetadataOrStr
from ..models.enums.x_amz_target_describe_flow_operation import XAmzTargetDescribeFlowOperationOrStr
from ..models.enums.x_amz_target_describe_rule_group_summary import XAmzTargetDescribeRuleGroupSummaryOrStr
from ..models.enums.x_amz_target_detach_rule_groups_from_proxy_configuration import (
    XAmzTargetDetachRuleGroupsFromProxyConfigurationOrStr,
)
from ..models.enums.x_amz_target_disassociate_availability_zones import XAmzTargetDisassociateAvailabilityZonesOrStr
from ..models.enums.x_amz_target_get_analysis_report_results import XAmzTargetGetAnalysisReportResultsOrStr
from ..models.enums.x_amz_target_list_analysis_reports import XAmzTargetListAnalysisReportsOrStr
from ..models.enums.x_amz_target_list_firewall_policies_v2 import XAmzTargetListFirewallPoliciesV2OrStr
from ..models.enums.x_amz_target_list_flow_operation_results import XAmzTargetListFlowOperationResultsOrStr
from ..models.enums.x_amz_target_list_flow_operations import XAmzTargetListFlowOperationsOrStr
from ..models.enums.x_amz_target_start_analysis_report import XAmzTargetStartAnalysisReportOrStr
from ..models.enums.x_amz_target_start_flow_capture import XAmzTargetStartFlowCaptureOrStr
from ..models.enums.x_amz_target_start_flow_flush import XAmzTargetStartFlowFlushOrStr
from ..models.enums.x_amz_target_update_availability_zone_change_protection import (
    XAmzTargetUpdateAvailabilityZoneChangeProtectionOrStr,
)
from ..models.enums.x_amz_target_update_firewall_analysis_settings import XAmzTargetUpdateFirewallAnalysisSettingsOrStr
from ..models.enums.x_amz_target_update_proxy_rule_group_priorities import XAmzTargetUpdateProxyRuleGroupPrioritiesOrStr
from ..models.enums.x_amz_target_update_proxy_rule_priorities import XAmzTargetUpdateProxyRulePrioritiesOrStr
from ..models.enums.x_amz_target_update_proxy_settings import XAmzTargetUpdateProxySettingsOrStr
from ..server.server import Server


class Operations:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = OperationsWithRawResponse(client, server, auth)

    def associate_availability_zones(
        self,
        x_amz_target: XAmzTargetAwsNetworkFirewallOperationsApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Associates the specified Availability Zones with a transit gateway-attached firewall. For each Availability
        Zone, Network Firewall creates a firewall endpoint to process traffic. You can specify one or more Availability
        Zones where you want to deploy the firewall. After adding Availability Zones, you must update your transit
        gateway route tables to direct traffic through the new firewall endpoints. Use DescribeFirewall to monitor the
        status of the new endpoints.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InsufficientCapacityException; InternalServerError InvalidOperationException;
                InvalidRequestException; InvalidTokenException; ResourceNotFoundException; ThrottlingException ``error``
                is ``RawError``."""
        return unwrap(
            self._with_raw_response.associate_availability_zones(x_amz_target, request_options=request_options)
        )

    def attach_rule_groups_to_proxy_configuration(
        self,
        x_amz_target: XAmzTargetAttachRuleGroupsToProxyConfigurationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Attaches ProxyRuleGroup resources to a ProxyConfiguration A Proxy Configuration defines the monitoring and
        protection behavior for a Proxy. The details of the behavior are defined in the rule groups that you add to your
        configuration.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidRequestException; ResourceNotFoundException; ThrottlingException
                ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.attach_rule_groups_to_proxy_configuration(
                x_amz_target, request_options=request_options
            ),
        )

    def describe_firewall_metadata(
        self,
        x_amz_target: XAmzTargetDescribeFirewallMetadataOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the high-level information about a firewall, including the Availability Zones where the Firewall is
        currently in use.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidRequestException; ResourceNotFoundException; ThrottlingException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_firewall_metadata(x_amz_target, request_options=request_options))

    def describe_flow_operation(
        self, x_amz_target: XAmzTargetDescribeFlowOperationOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns key information about a specific flow operation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidRequestException; ResourceNotFoundException; ThrottlingException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_flow_operation(x_amz_target, request_options=request_options))

    def describe_rule_group_summary(
        self,
        x_amz_target: XAmzTargetDescribeRuleGroupSummaryOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns detailed information for a stateful rule group. For active threat defense Amazon Web Services managed
        rule groups, this operation provides insight into the protections enabled by the rule group, based on Suricata
        rule metadata fields. Summaries are available for rule groups you manage and for active threat defense Amazon
        Web Services managed rule groups. To modify how threat information appears in summaries, use the
        SummaryConfiguration parameter in UpdateRuleGroup.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidRequestException; ResourceNotFoundException; ThrottlingException
                ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.describe_rule_group_summary(x_amz_target, request_options=request_options)
        )

    def detach_rule_groups_from_proxy_configuration(
        self,
        x_amz_target: XAmzTargetDetachRuleGroupsFromProxyConfigurationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Detaches ProxyRuleGroup resources from a ProxyConfiguration A Proxy Configuration defines the monitoring and
        protection behavior for a Proxy. The details of the behavior are defined in the rule groups that you add to your
        configuration.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidRequestException; ResourceNotFoundException; ThrottlingException
                ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.detach_rule_groups_from_proxy_configuration(
                x_amz_target, request_options=request_options
            ),
        )

    def disassociate_availability_zones(
        self,
        x_amz_target: XAmzTargetDisassociateAvailabilityZonesOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Removes the specified Availability Zone associations from a transit gateway-attached firewall. This removes
        the firewall endpoints from these Availability Zones and stops traffic filtering in those zones. Before removing
        an Availability Zone, ensure you've updated your transit gateway route tables to redirect traffic appropriately.
        If AvailabilityZoneChangeProtection is enabled, you must first disable it using
        UpdateAvailabilityZoneChangeProtection. To verify the status of your Availability Zone changes, use
        DescribeFirewall.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidOperationException; InvalidRequestException; InvalidTokenException;
                ResourceNotFoundException; ThrottlingException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.disassociate_availability_zones(x_amz_target, request_options=request_options)
        )

    def get_analysis_report_results(
        self,
        x_amz_target: XAmzTargetGetAnalysisReportResultsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """The results of a COMPLETED analysis report generated with StartAnalysisReport. For more information, see
        AnalysisTypeReportResult.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidRequestException; ResourceNotFoundException; ThrottlingException
                ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.get_analysis_report_results(x_amz_target, request_options=request_options)
        )

    def list_analysis_reports(
        self, x_amz_target: XAmzTargetListAnalysisReportsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns a list of all traffic analysis reports generated within the last 30 days.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidRequestException; ResourceNotFoundException; ThrottlingException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_analysis_reports(x_amz_target, request_options=request_options))

    def list_firewall_policies_v2(
        self,
        x_amz_target: XAmzTargetListFirewallPoliciesV2OrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves the metadata for the Next Generation policies that you have defined. Depending on your setting for
        max results and the number of firewall policies, a single call might not return the full list.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidRequestException; ThrottlingException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_firewall_policies_v2(x_amz_target, request_options=request_options))

    def list_flow_operation_results(
        self,
        x_amz_target: XAmzTargetListFlowOperationResultsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the results of a specific flow operation. Flow operations let you manage the flows tracked in the
        flow table, also known as the firewall table. A flow is network traffic that is monitored by a firewall, either
        by stateful or stateless rules. For traffic to be considered part of a flow, it must share Destination,
        DestinationPort, Direction, Protocol, Source, and SourcePort.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidRequestException; ResourceNotFoundException; ThrottlingException
                ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.list_flow_operation_results(x_amz_target, request_options=request_options)
        )

    def list_flow_operations(
        self, x_amz_target: XAmzTargetListFlowOperationsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns a list of all flow operations ran in a specific firewall. You can optionally narrow the request scope
        by specifying the operation type or Availability Zone associated with a firewall's flow operations. Flow
        operations let you manage the flows tracked in the flow table, also known as the firewall table. A flow is
        network traffic that is monitored by a firewall, either by stateful or stateless rules. For traffic to be
        considered part of a flow, it must share Destination, DestinationPort, Direction, Protocol, Source, and
        SourcePort.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidRequestException; ResourceNotFoundException; ThrottlingException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_flow_operations(x_amz_target, request_options=request_options))

    def start_analysis_report(
        self, x_amz_target: XAmzTargetStartAnalysisReportOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Generates a traffic analysis report for the timeframe and traffic type you specify. For information on the
        contents of a traffic analysis report, see AnalysisReport.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidRequestException; ResourceNotFoundException; ThrottlingException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.start_analysis_report(x_amz_target, request_options=request_options))

    def start_flow_capture(
        self, x_amz_target: XAmzTargetStartFlowCaptureOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Begins capturing the flows in a firewall, according to the filters you define. Captures are similar, but not
        identical to snapshots. Capture operations provide visibility into flows that are not closed and are tracked by
        a firewall's flow table. Unlike snapshots, captures are a time-boxed view. A flow is network traffic that is
        monitored by a firewall, either by stateful or stateless rules. For traffic to be considered part of a flow, it
        must share Destination, DestinationPort, Direction, Protocol, Source, and SourcePort. To avoid encountering
        operation limits, you should avoid starting captures with broad filters, like wide IP ranges. Instead, we
        recommend you define more specific criteria with FlowFilters, like narrow IP ranges, ports, or protocols.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidRequestException; ResourceNotFoundException; ThrottlingException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.start_flow_capture(x_amz_target, request_options=request_options))

    def start_flow_flush(
        self, x_amz_target: XAmzTargetStartFlowFlushOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Begins the flushing of traffic from the firewall, according to the filters you define. When the operation
        starts, impacted flows are temporarily marked as timed out before the Suricata engine prunes, or flushes, the
        flows from the firewall table. While the flush completes, impacted flows are processed as midstream traffic.
        This may result in a temporary increase in midstream traffic metrics. We recommend that you double check your
        stream exception policy before you perform a flush operation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidRequestException; ResourceNotFoundException; ThrottlingException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.start_flow_flush(x_amz_target, request_options=request_options))

    def update_availability_zone_change_protection(
        self,
        x_amz_target: XAmzTargetUpdateAvailabilityZoneChangeProtectionOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Modifies the AvailabilityZoneChangeProtection setting for a transit gateway-attached firewall. When enabled,
        this setting prevents accidental changes to the firewall's Availability Zone configuration. This helps protect
        against disrupting traffic flow in production environments. When enabled, you must disable this protection
        before using AssociateAvailabilityZones or DisassociateAvailabilityZones to modify the firewall's Availability
        Zone configuration.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidRequestException; InvalidTokenException; ResourceNotFoundException;
                ResourceOwnerCheckException; ThrottlingException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.update_availability_zone_change_protection(
                x_amz_target, request_options=request_options
            ),
        )

    def update_firewall_analysis_settings(
        self,
        x_amz_target: XAmzTargetUpdateFirewallAnalysisSettingsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Enables specific types of firewall analysis on a specific firewall you define.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidRequestException; InvalidTokenException; ResourceNotFoundException;
                ThrottlingException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.update_firewall_analysis_settings(x_amz_target, request_options=request_options)
        )

    def update_proxy_rule_group_priorities(
        self,
        x_amz_target: XAmzTargetUpdateProxyRuleGroupPrioritiesOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Updates proxy rule group priorities within a proxy configuration.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidRequestException; ResourceNotFoundException; ThrottlingException
                ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.update_proxy_rule_group_priorities(x_amz_target, request_options=request_options)
        )

    def update_proxy_rule_priorities(
        self,
        x_amz_target: XAmzTargetUpdateProxyRulePrioritiesOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Updates proxy rule priorities within a proxy rule group.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidRequestException; ResourceNotFoundException; ThrottlingException
                ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.update_proxy_rule_priorities(x_amz_target, request_options=request_options)
        )

    def update_proxy_settings(
        self, x_amz_target: XAmzTargetUpdateProxySettingsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Modifies the proxy listener configuration of a proxy mode firewall. Proxy mode firewalls are created with
        NoSourcePreservation set to TRUE. Use this operation to change the ports and protocols on which the firewall's
        proxy listens for traffic.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidOperationException; InvalidRequestException; InvalidTokenException;
                ResourceNotFoundException; ResourceOwnerCheckException; ThrottlingException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.update_proxy_settings(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> OperationsWithRawResponse:
        return self._with_raw_response


class AsyncOperations:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncOperationsWithRawResponse(client, server, auth)

    async def associate_availability_zones(
        self,
        x_amz_target: XAmzTargetAwsNetworkFirewallOperationsApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Associates the specified Availability Zones with a transit gateway-attached firewall. For each Availability
        Zone, Network Firewall creates a firewall endpoint to process traffic. You can specify one or more Availability
        Zones where you want to deploy the firewall. After adding Availability Zones, you must update your transit
        gateway route tables to direct traffic through the new firewall endpoints. Use DescribeFirewall to monitor the
        status of the new endpoints.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InsufficientCapacityException; InternalServerError InvalidOperationException;
                InvalidRequestException; InvalidTokenException; ResourceNotFoundException; ThrottlingException ``error``
                is ``RawError``."""
        return unwrap(
            await self._with_raw_response.associate_availability_zones(x_amz_target, request_options=request_options)
        )

    async def attach_rule_groups_to_proxy_configuration(
        self,
        x_amz_target: XAmzTargetAttachRuleGroupsToProxyConfigurationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Attaches ProxyRuleGroup resources to a ProxyConfiguration A Proxy Configuration defines the monitoring and
        protection behavior for a Proxy. The details of the behavior are defined in the rule groups that you add to your
        configuration.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidRequestException; ResourceNotFoundException; ThrottlingException
                ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.attach_rule_groups_to_proxy_configuration(
                x_amz_target, request_options=request_options
            ),
        )

    async def describe_firewall_metadata(
        self,
        x_amz_target: XAmzTargetDescribeFirewallMetadataOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the high-level information about a firewall, including the Availability Zones where the Firewall is
        currently in use.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidRequestException; ResourceNotFoundException; ThrottlingException
                ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_firewall_metadata(x_amz_target, request_options=request_options)
        )

    async def describe_flow_operation(
        self,
        x_amz_target: XAmzTargetDescribeFlowOperationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns key information about a specific flow operation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidRequestException; ResourceNotFoundException; ThrottlingException
                ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_flow_operation(x_amz_target, request_options=request_options)
        )

    async def describe_rule_group_summary(
        self,
        x_amz_target: XAmzTargetDescribeRuleGroupSummaryOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns detailed information for a stateful rule group. For active threat defense Amazon Web Services managed
        rule groups, this operation provides insight into the protections enabled by the rule group, based on Suricata
        rule metadata fields. Summaries are available for rule groups you manage and for active threat defense Amazon
        Web Services managed rule groups. To modify how threat information appears in summaries, use the
        SummaryConfiguration parameter in UpdateRuleGroup.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidRequestException; ResourceNotFoundException; ThrottlingException
                ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_rule_group_summary(x_amz_target, request_options=request_options)
        )

    async def detach_rule_groups_from_proxy_configuration(
        self,
        x_amz_target: XAmzTargetDetachRuleGroupsFromProxyConfigurationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Detaches ProxyRuleGroup resources from a ProxyConfiguration A Proxy Configuration defines the monitoring and
        protection behavior for a Proxy. The details of the behavior are defined in the rule groups that you add to your
        configuration.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidRequestException; ResourceNotFoundException; ThrottlingException
                ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.detach_rule_groups_from_proxy_configuration(
                x_amz_target, request_options=request_options
            ),
        )

    async def disassociate_availability_zones(
        self,
        x_amz_target: XAmzTargetDisassociateAvailabilityZonesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Removes the specified Availability Zone associations from a transit gateway-attached firewall. This removes
        the firewall endpoints from these Availability Zones and stops traffic filtering in those zones. Before removing
        an Availability Zone, ensure you've updated your transit gateway route tables to redirect traffic appropriately.
        If AvailabilityZoneChangeProtection is enabled, you must first disable it using
        UpdateAvailabilityZoneChangeProtection. To verify the status of your Availability Zone changes, use
        DescribeFirewall.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidOperationException; InvalidRequestException; InvalidTokenException;
                ResourceNotFoundException; ThrottlingException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.disassociate_availability_zones(x_amz_target, request_options=request_options)
        )

    async def get_analysis_report_results(
        self,
        x_amz_target: XAmzTargetGetAnalysisReportResultsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """The results of a COMPLETED analysis report generated with StartAnalysisReport. For more information, see
        AnalysisTypeReportResult.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidRequestException; ResourceNotFoundException; ThrottlingException
                ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_analysis_report_results(x_amz_target, request_options=request_options)
        )

    async def list_analysis_reports(
        self,
        x_amz_target: XAmzTargetListAnalysisReportsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a list of all traffic analysis reports generated within the last 30 days.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidRequestException; ResourceNotFoundException; ThrottlingException
                ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_analysis_reports(x_amz_target, request_options=request_options)
        )

    async def list_firewall_policies_v2(
        self,
        x_amz_target: XAmzTargetListFirewallPoliciesV2OrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves the metadata for the Next Generation policies that you have defined. Depending on your setting for
        max results and the number of firewall policies, a single call might not return the full list.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidRequestException; ThrottlingException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_firewall_policies_v2(x_amz_target, request_options=request_options)
        )

    async def list_flow_operation_results(
        self,
        x_amz_target: XAmzTargetListFlowOperationResultsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the results of a specific flow operation. Flow operations let you manage the flows tracked in the
        flow table, also known as the firewall table. A flow is network traffic that is monitored by a firewall, either
        by stateful or stateless rules. For traffic to be considered part of a flow, it must share Destination,
        DestinationPort, Direction, Protocol, Source, and SourcePort.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidRequestException; ResourceNotFoundException; ThrottlingException
                ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_flow_operation_results(x_amz_target, request_options=request_options)
        )

    async def list_flow_operations(
        self,
        x_amz_target: XAmzTargetListFlowOperationsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a list of all flow operations ran in a specific firewall. You can optionally narrow the request scope
        by specifying the operation type or Availability Zone associated with a firewall's flow operations. Flow
        operations let you manage the flows tracked in the flow table, also known as the firewall table. A flow is
        network traffic that is monitored by a firewall, either by stateful or stateless rules. For traffic to be
        considered part of a flow, it must share Destination, DestinationPort, Direction, Protocol, Source, and
        SourcePort.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidRequestException; ResourceNotFoundException; ThrottlingException
                ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.list_flow_operations(x_amz_target, request_options=request_options))

    async def start_analysis_report(
        self,
        x_amz_target: XAmzTargetStartAnalysisReportOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Generates a traffic analysis report for the timeframe and traffic type you specify. For information on the
        contents of a traffic analysis report, see AnalysisReport.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidRequestException; ResourceNotFoundException; ThrottlingException
                ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.start_analysis_report(x_amz_target, request_options=request_options)
        )

    async def start_flow_capture(
        self, x_amz_target: XAmzTargetStartFlowCaptureOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Begins capturing the flows in a firewall, according to the filters you define. Captures are similar, but not
        identical to snapshots. Capture operations provide visibility into flows that are not closed and are tracked by
        a firewall's flow table. Unlike snapshots, captures are a time-boxed view. A flow is network traffic that is
        monitored by a firewall, either by stateful or stateless rules. For traffic to be considered part of a flow, it
        must share Destination, DestinationPort, Direction, Protocol, Source, and SourcePort. To avoid encountering
        operation limits, you should avoid starting captures with broad filters, like wide IP ranges. Instead, we
        recommend you define more specific criteria with FlowFilters, like narrow IP ranges, ports, or protocols.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidRequestException; ResourceNotFoundException; ThrottlingException
                ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.start_flow_capture(x_amz_target, request_options=request_options))

    async def start_flow_flush(
        self, x_amz_target: XAmzTargetStartFlowFlushOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Begins the flushing of traffic from the firewall, according to the filters you define. When the operation
        starts, impacted flows are temporarily marked as timed out before the Suricata engine prunes, or flushes, the
        flows from the firewall table. While the flush completes, impacted flows are processed as midstream traffic.
        This may result in a temporary increase in midstream traffic metrics. We recommend that you double check your
        stream exception policy before you perform a flush operation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidRequestException; ResourceNotFoundException; ThrottlingException
                ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.start_flow_flush(x_amz_target, request_options=request_options))

    async def update_availability_zone_change_protection(
        self,
        x_amz_target: XAmzTargetUpdateAvailabilityZoneChangeProtectionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Modifies the AvailabilityZoneChangeProtection setting for a transit gateway-attached firewall. When enabled,
        this setting prevents accidental changes to the firewall's Availability Zone configuration. This helps protect
        against disrupting traffic flow in production environments. When enabled, you must disable this protection
        before using AssociateAvailabilityZones or DisassociateAvailabilityZones to modify the firewall's Availability
        Zone configuration.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidRequestException; InvalidTokenException; ResourceNotFoundException;
                ResourceOwnerCheckException; ThrottlingException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.update_availability_zone_change_protection(
                x_amz_target, request_options=request_options
            ),
        )

    async def update_firewall_analysis_settings(
        self,
        x_amz_target: XAmzTargetUpdateFirewallAnalysisSettingsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Enables specific types of firewall analysis on a specific firewall you define.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidRequestException; InvalidTokenException; ResourceNotFoundException;
                ThrottlingException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.update_firewall_analysis_settings(
                x_amz_target, request_options=request_options
            ),
        )

    async def update_proxy_rule_group_priorities(
        self,
        x_amz_target: XAmzTargetUpdateProxyRuleGroupPrioritiesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Updates proxy rule group priorities within a proxy configuration.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidRequestException; ResourceNotFoundException; ThrottlingException
                ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.update_proxy_rule_group_priorities(
                x_amz_target, request_options=request_options
            ),
        )

    async def update_proxy_rule_priorities(
        self,
        x_amz_target: XAmzTargetUpdateProxyRulePrioritiesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Updates proxy rule priorities within a proxy rule group.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidRequestException; ResourceNotFoundException; ThrottlingException
                ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.update_proxy_rule_priorities(x_amz_target, request_options=request_options)
        )

    async def update_proxy_settings(
        self,
        x_amz_target: XAmzTargetUpdateProxySettingsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Modifies the proxy listener configuration of a proxy mode firewall. Proxy mode firewalls are created with
        NoSourcePreservation set to TRUE. Use this operation to change the ports and protocols on which the firewall's
        proxy listens for traffic.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidOperationException; InvalidRequestException; InvalidTokenException;
                ResourceNotFoundException; ResourceOwnerCheckException; ThrottlingException ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.update_proxy_settings(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncOperationsWithRawResponse:
        return self._with_raw_response


class OperationsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def associate_availability_zones(
        self,
        x_amz_target: XAmzTargetAwsNetworkFirewallOperationsApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AssociateAvailabilityZonesErrorBody]:
        """Associates the specified Availability Zones with a transit gateway-attached firewall. For each Availability
        Zone, Network Firewall creates a firewall endpoint to process traffic. You can specify one or more Availability
        Zones where you want to deploy the firewall. After adding Availability Zones, you must update your transit
        gateway route tables to direct traffic through the new firewall endpoints. Use DescribeFirewall to monitor the
        status of the new endpoints.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#AssociateAvailabilityZones"),
            headers=[
                param[XAmzTargetAwsNetworkFirewallOperationsApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=associate_availability_zones_error_mapper,
            request_options=request_options,
        )

    def attach_rule_groups_to_proxy_configuration(
        self,
        x_amz_target: XAmzTargetAttachRuleGroupsToProxyConfigurationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AttachRuleGroupsToProxyConfigurationErrorBody]:
        """Attaches ProxyRuleGroup resources to a ProxyConfiguration A Proxy Configuration defines the monitoring and
        protection behavior for a Proxy. The details of the behavior are defined in the rule groups that you add to your
        configuration.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#AttachRuleGroupsToProxyConfiguration"),
            headers=[
                param[XAmzTargetAttachRuleGroupsToProxyConfigurationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=attach_rule_groups_to_proxy_configuration_error_mapper,
            request_options=request_options,
        )

    def describe_firewall_metadata(
        self,
        x_amz_target: XAmzTargetDescribeFirewallMetadataOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeFirewallMetadataErrorBody]:
        """Returns the high-level information about a firewall, including the Availability Zones where the Firewall is
        currently in use.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeFirewallMetadata"),
            headers=[
                param[XAmzTargetDescribeFirewallMetadataOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_firewall_metadata_error_mapper,
            request_options=request_options,
        )

    def describe_flow_operation(
        self, x_amz_target: XAmzTargetDescribeFlowOperationOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribeFlowOperationErrorBody]:
        """Returns key information about a specific flow operation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeFlowOperation"),
            headers=[
                param[XAmzTargetDescribeFlowOperationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_flow_operation_error_mapper,
            request_options=request_options,
        )

    def describe_rule_group_summary(
        self,
        x_amz_target: XAmzTargetDescribeRuleGroupSummaryOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeRuleGroupSummaryErrorBody]:
        """Returns detailed information for a stateful rule group. For active threat defense Amazon Web Services managed
        rule groups, this operation provides insight into the protections enabled by the rule group, based on Suricata
        rule metadata fields. Summaries are available for rule groups you manage and for active threat defense Amazon
        Web Services managed rule groups. To modify how threat information appears in summaries, use the
        SummaryConfiguration parameter in UpdateRuleGroup.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeRuleGroupSummary"),
            headers=[
                param[XAmzTargetDescribeRuleGroupSummaryOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_rule_group_summary_error_mapper,
            request_options=request_options,
        )

    def detach_rule_groups_from_proxy_configuration(
        self,
        x_amz_target: XAmzTargetDetachRuleGroupsFromProxyConfigurationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DetachRuleGroupsFromProxyConfigurationErrorBody]:
        """Detaches ProxyRuleGroup resources from a ProxyConfiguration A Proxy Configuration defines the monitoring and
        protection behavior for a Proxy. The details of the behavior are defined in the rule groups that you add to your
        configuration.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DetachRuleGroupsFromProxyConfiguration"),
            headers=[
                param[XAmzTargetDetachRuleGroupsFromProxyConfigurationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=detach_rule_groups_from_proxy_configuration_error_mapper,
            request_options=request_options,
        )

    def disassociate_availability_zones(
        self,
        x_amz_target: XAmzTargetDisassociateAvailabilityZonesOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DisassociateAvailabilityZonesErrorBody]:
        """Removes the specified Availability Zone associations from a transit gateway-attached firewall. This removes
        the firewall endpoints from these Availability Zones and stops traffic filtering in those zones. Before removing
        an Availability Zone, ensure you've updated your transit gateway route tables to redirect traffic appropriately.
        If AvailabilityZoneChangeProtection is enabled, you must first disable it using
        UpdateAvailabilityZoneChangeProtection. To verify the status of your Availability Zone changes, use
        DescribeFirewall.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DisassociateAvailabilityZones"),
            headers=[
                param[XAmzTargetDisassociateAvailabilityZonesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=disassociate_availability_zones_error_mapper,
            request_options=request_options,
        )

    def get_analysis_report_results(
        self,
        x_amz_target: XAmzTargetGetAnalysisReportResultsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetAnalysisReportResultsErrorBody]:
        """The results of a COMPLETED analysis report generated with StartAnalysisReport. For more information, see
        AnalysisTypeReportResult.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetAnalysisReportResults"),
            headers=[
                param[XAmzTargetGetAnalysisReportResultsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_analysis_report_results_error_mapper,
            request_options=request_options,
        )

    def list_analysis_reports(
        self, x_amz_target: XAmzTargetListAnalysisReportsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListAnalysisReportsErrorBody]:
        """Returns a list of all traffic analysis reports generated within the last 30 days.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListAnalysisReports"),
            headers=[
                param[XAmzTargetListAnalysisReportsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_analysis_reports_error_mapper,
            request_options=request_options,
        )

    def list_firewall_policies_v2(
        self,
        x_amz_target: XAmzTargetListFirewallPoliciesV2OrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListFirewallPoliciesV2ErrorBody]:
        """Retrieves the metadata for the Next Generation policies that you have defined. Depending on your setting for
        max results and the number of firewall policies, a single call might not return the full list.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListFirewallPoliciesV2"),
            headers=[
                param[XAmzTargetListFirewallPoliciesV2OrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_firewall_policies_v2_error_mapper,
            request_options=request_options,
        )

    def list_flow_operation_results(
        self,
        x_amz_target: XAmzTargetListFlowOperationResultsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListFlowOperationResultsErrorBody]:
        """Returns the results of a specific flow operation. Flow operations let you manage the flows tracked in the
        flow table, also known as the firewall table. A flow is network traffic that is monitored by a firewall, either
        by stateful or stateless rules. For traffic to be considered part of a flow, it must share Destination,
        DestinationPort, Direction, Protocol, Source, and SourcePort.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListFlowOperationResults"),
            headers=[
                param[XAmzTargetListFlowOperationResultsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_flow_operation_results_error_mapper,
            request_options=request_options,
        )

    def list_flow_operations(
        self, x_amz_target: XAmzTargetListFlowOperationsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListFlowOperationsErrorBody]:
        """Returns a list of all flow operations ran in a specific firewall. You can optionally narrow the request scope
        by specifying the operation type or Availability Zone associated with a firewall's flow operations. Flow
        operations let you manage the flows tracked in the flow table, also known as the firewall table. A flow is
        network traffic that is monitored by a firewall, either by stateful or stateless rules. For traffic to be
        considered part of a flow, it must share Destination, DestinationPort, Direction, Protocol, Source, and
        SourcePort.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListFlowOperations"),
            headers=[
                param[XAmzTargetListFlowOperationsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_flow_operations_error_mapper,
            request_options=request_options,
        )

    def start_analysis_report(
        self, x_amz_target: XAmzTargetStartAnalysisReportOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, StartAnalysisReportErrorBody]:
        """Generates a traffic analysis report for the timeframe and traffic type you specify. For information on the
        contents of a traffic analysis report, see AnalysisReport.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#StartAnalysisReport"),
            headers=[
                param[XAmzTargetStartAnalysisReportOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=start_analysis_report_error_mapper,
            request_options=request_options,
        )

    def start_flow_capture(
        self, x_amz_target: XAmzTargetStartFlowCaptureOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, StartFlowCaptureErrorBody]:
        """Begins capturing the flows in a firewall, according to the filters you define. Captures are similar, but not
        identical to snapshots. Capture operations provide visibility into flows that are not closed and are tracked by
        a firewall's flow table. Unlike snapshots, captures are a time-boxed view. A flow is network traffic that is
        monitored by a firewall, either by stateful or stateless rules. For traffic to be considered part of a flow, it
        must share Destination, DestinationPort, Direction, Protocol, Source, and SourcePort. To avoid encountering
        operation limits, you should avoid starting captures with broad filters, like wide IP ranges. Instead, we
        recommend you define more specific criteria with FlowFilters, like narrow IP ranges, ports, or protocols.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#StartFlowCapture"),
            headers=[
                param[XAmzTargetStartFlowCaptureOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=start_flow_capture_error_mapper,
            request_options=request_options,
        )

    def start_flow_flush(
        self, x_amz_target: XAmzTargetStartFlowFlushOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, StartFlowFlushErrorBody]:
        """Begins the flushing of traffic from the firewall, according to the filters you define. When the operation
        starts, impacted flows are temporarily marked as timed out before the Suricata engine prunes, or flushes, the
        flows from the firewall table. While the flush completes, impacted flows are processed as midstream traffic.
        This may result in a temporary increase in midstream traffic metrics. We recommend that you double check your
        stream exception policy before you perform a flush operation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#StartFlowFlush"),
            headers=[
                param[XAmzTargetStartFlowFlushOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=start_flow_flush_error_mapper,
            request_options=request_options,
        )

    def update_availability_zone_change_protection(
        self,
        x_amz_target: XAmzTargetUpdateAvailabilityZoneChangeProtectionOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateAvailabilityZoneChangeProtectionErrorBody]:
        """Modifies the AvailabilityZoneChangeProtection setting for a transit gateway-attached firewall. When enabled,
        this setting prevents accidental changes to the firewall's Availability Zone configuration. This helps protect
        against disrupting traffic flow in production environments. When enabled, you must disable this protection
        before using AssociateAvailabilityZones or DisassociateAvailabilityZones to modify the firewall's Availability
        Zone configuration.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateAvailabilityZoneChangeProtection"),
            headers=[
                param[XAmzTargetUpdateAvailabilityZoneChangeProtectionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_availability_zone_change_protection_error_mapper,
            request_options=request_options,
        )

    def update_firewall_analysis_settings(
        self,
        x_amz_target: XAmzTargetUpdateFirewallAnalysisSettingsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateFirewallAnalysisSettingsErrorBody]:
        """Enables specific types of firewall analysis on a specific firewall you define.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateFirewallAnalysisSettings"),
            headers=[
                param[XAmzTargetUpdateFirewallAnalysisSettingsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_firewall_analysis_settings_error_mapper,
            request_options=request_options,
        )

    def update_proxy_rule_group_priorities(
        self,
        x_amz_target: XAmzTargetUpdateProxyRuleGroupPrioritiesOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateProxyRuleGroupPrioritiesErrorBody]:
        """Updates proxy rule group priorities within a proxy configuration.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateProxyRuleGroupPriorities"),
            headers=[
                param[XAmzTargetUpdateProxyRuleGroupPrioritiesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_proxy_rule_group_priorities_error_mapper,
            request_options=request_options,
        )

    def update_proxy_rule_priorities(
        self,
        x_amz_target: XAmzTargetUpdateProxyRulePrioritiesOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateProxyRulePrioritiesErrorBody]:
        """Updates proxy rule priorities within a proxy rule group.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateProxyRulePriorities"),
            headers=[
                param[XAmzTargetUpdateProxyRulePrioritiesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_proxy_rule_priorities_error_mapper,
            request_options=request_options,
        )

    def update_proxy_settings(
        self, x_amz_target: XAmzTargetUpdateProxySettingsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateProxySettingsErrorBody]:
        """Modifies the proxy listener configuration of a proxy mode firewall. Proxy mode firewalls are created with
        NoSourcePreservation set to TRUE. Use this operation to change the ports and protocols on which the firewall's
        proxy listens for traffic.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateProxySettings"),
            headers=[
                param[XAmzTargetUpdateProxySettingsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_proxy_settings_error_mapper,
            request_options=request_options,
        )


class AsyncOperationsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def associate_availability_zones(
        self,
        x_amz_target: XAmzTargetAwsNetworkFirewallOperationsApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AssociateAvailabilityZonesErrorBody]:
        """Associates the specified Availability Zones with a transit gateway-attached firewall. For each Availability
        Zone, Network Firewall creates a firewall endpoint to process traffic. You can specify one or more Availability
        Zones where you want to deploy the firewall. After adding Availability Zones, you must update your transit
        gateway route tables to direct traffic through the new firewall endpoints. Use DescribeFirewall to monitor the
        status of the new endpoints.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#AssociateAvailabilityZones"),
            headers=[
                param[XAmzTargetAwsNetworkFirewallOperationsApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=associate_availability_zones_error_mapper,
            request_options=request_options,
        )

    async def attach_rule_groups_to_proxy_configuration(
        self,
        x_amz_target: XAmzTargetAttachRuleGroupsToProxyConfigurationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AttachRuleGroupsToProxyConfigurationErrorBody]:
        """Attaches ProxyRuleGroup resources to a ProxyConfiguration A Proxy Configuration defines the monitoring and
        protection behavior for a Proxy. The details of the behavior are defined in the rule groups that you add to your
        configuration.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#AttachRuleGroupsToProxyConfiguration"),
            headers=[
                param[XAmzTargetAttachRuleGroupsToProxyConfigurationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=attach_rule_groups_to_proxy_configuration_error_mapper,
            request_options=request_options,
        )

    async def describe_firewall_metadata(
        self,
        x_amz_target: XAmzTargetDescribeFirewallMetadataOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeFirewallMetadataErrorBody]:
        """Returns the high-level information about a firewall, including the Availability Zones where the Firewall is
        currently in use.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeFirewallMetadata"),
            headers=[
                param[XAmzTargetDescribeFirewallMetadataOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_firewall_metadata_error_mapper,
            request_options=request_options,
        )

    async def describe_flow_operation(
        self,
        x_amz_target: XAmzTargetDescribeFlowOperationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeFlowOperationErrorBody]:
        """Returns key information about a specific flow operation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeFlowOperation"),
            headers=[
                param[XAmzTargetDescribeFlowOperationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_flow_operation_error_mapper,
            request_options=request_options,
        )

    async def describe_rule_group_summary(
        self,
        x_amz_target: XAmzTargetDescribeRuleGroupSummaryOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeRuleGroupSummaryErrorBody]:
        """Returns detailed information for a stateful rule group. For active threat defense Amazon Web Services managed
        rule groups, this operation provides insight into the protections enabled by the rule group, based on Suricata
        rule metadata fields. Summaries are available for rule groups you manage and for active threat defense Amazon
        Web Services managed rule groups. To modify how threat information appears in summaries, use the
        SummaryConfiguration parameter in UpdateRuleGroup.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeRuleGroupSummary"),
            headers=[
                param[XAmzTargetDescribeRuleGroupSummaryOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_rule_group_summary_error_mapper,
            request_options=request_options,
        )

    async def detach_rule_groups_from_proxy_configuration(
        self,
        x_amz_target: XAmzTargetDetachRuleGroupsFromProxyConfigurationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DetachRuleGroupsFromProxyConfigurationErrorBody]:
        """Detaches ProxyRuleGroup resources from a ProxyConfiguration A Proxy Configuration defines the monitoring and
        protection behavior for a Proxy. The details of the behavior are defined in the rule groups that you add to your
        configuration.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DetachRuleGroupsFromProxyConfiguration"),
            headers=[
                param[XAmzTargetDetachRuleGroupsFromProxyConfigurationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=detach_rule_groups_from_proxy_configuration_error_mapper,
            request_options=request_options,
        )

    async def disassociate_availability_zones(
        self,
        x_amz_target: XAmzTargetDisassociateAvailabilityZonesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DisassociateAvailabilityZonesErrorBody]:
        """Removes the specified Availability Zone associations from a transit gateway-attached firewall. This removes
        the firewall endpoints from these Availability Zones and stops traffic filtering in those zones. Before removing
        an Availability Zone, ensure you've updated your transit gateway route tables to redirect traffic appropriately.
        If AvailabilityZoneChangeProtection is enabled, you must first disable it using
        UpdateAvailabilityZoneChangeProtection. To verify the status of your Availability Zone changes, use
        DescribeFirewall.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DisassociateAvailabilityZones"),
            headers=[
                param[XAmzTargetDisassociateAvailabilityZonesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=disassociate_availability_zones_error_mapper,
            request_options=request_options,
        )

    async def get_analysis_report_results(
        self,
        x_amz_target: XAmzTargetGetAnalysisReportResultsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetAnalysisReportResultsErrorBody]:
        """The results of a COMPLETED analysis report generated with StartAnalysisReport. For more information, see
        AnalysisTypeReportResult.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetAnalysisReportResults"),
            headers=[
                param[XAmzTargetGetAnalysisReportResultsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_analysis_report_results_error_mapper,
            request_options=request_options,
        )

    async def list_analysis_reports(
        self,
        x_amz_target: XAmzTargetListAnalysisReportsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListAnalysisReportsErrorBody]:
        """Returns a list of all traffic analysis reports generated within the last 30 days.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListAnalysisReports"),
            headers=[
                param[XAmzTargetListAnalysisReportsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_analysis_reports_error_mapper,
            request_options=request_options,
        )

    async def list_firewall_policies_v2(
        self,
        x_amz_target: XAmzTargetListFirewallPoliciesV2OrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListFirewallPoliciesV2ErrorBody]:
        """Retrieves the metadata for the Next Generation policies that you have defined. Depending on your setting for
        max results and the number of firewall policies, a single call might not return the full list.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListFirewallPoliciesV2"),
            headers=[
                param[XAmzTargetListFirewallPoliciesV2OrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_firewall_policies_v2_error_mapper,
            request_options=request_options,
        )

    async def list_flow_operation_results(
        self,
        x_amz_target: XAmzTargetListFlowOperationResultsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListFlowOperationResultsErrorBody]:
        """Returns the results of a specific flow operation. Flow operations let you manage the flows tracked in the
        flow table, also known as the firewall table. A flow is network traffic that is monitored by a firewall, either
        by stateful or stateless rules. For traffic to be considered part of a flow, it must share Destination,
        DestinationPort, Direction, Protocol, Source, and SourcePort.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListFlowOperationResults"),
            headers=[
                param[XAmzTargetListFlowOperationResultsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_flow_operation_results_error_mapper,
            request_options=request_options,
        )

    async def list_flow_operations(
        self,
        x_amz_target: XAmzTargetListFlowOperationsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListFlowOperationsErrorBody]:
        """Returns a list of all flow operations ran in a specific firewall. You can optionally narrow the request scope
        by specifying the operation type or Availability Zone associated with a firewall's flow operations. Flow
        operations let you manage the flows tracked in the flow table, also known as the firewall table. A flow is
        network traffic that is monitored by a firewall, either by stateful or stateless rules. For traffic to be
        considered part of a flow, it must share Destination, DestinationPort, Direction, Protocol, Source, and
        SourcePort.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListFlowOperations"),
            headers=[
                param[XAmzTargetListFlowOperationsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_flow_operations_error_mapper,
            request_options=request_options,
        )

    async def start_analysis_report(
        self,
        x_amz_target: XAmzTargetStartAnalysisReportOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, StartAnalysisReportErrorBody]:
        """Generates a traffic analysis report for the timeframe and traffic type you specify. For information on the
        contents of a traffic analysis report, see AnalysisReport.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#StartAnalysisReport"),
            headers=[
                param[XAmzTargetStartAnalysisReportOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=start_analysis_report_error_mapper,
            request_options=request_options,
        )

    async def start_flow_capture(
        self, x_amz_target: XAmzTargetStartFlowCaptureOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, StartFlowCaptureErrorBody]:
        """Begins capturing the flows in a firewall, according to the filters you define. Captures are similar, but not
        identical to snapshots. Capture operations provide visibility into flows that are not closed and are tracked by
        a firewall's flow table. Unlike snapshots, captures are a time-boxed view. A flow is network traffic that is
        monitored by a firewall, either by stateful or stateless rules. For traffic to be considered part of a flow, it
        must share Destination, DestinationPort, Direction, Protocol, Source, and SourcePort. To avoid encountering
        operation limits, you should avoid starting captures with broad filters, like wide IP ranges. Instead, we
        recommend you define more specific criteria with FlowFilters, like narrow IP ranges, ports, or protocols.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#StartFlowCapture"),
            headers=[
                param[XAmzTargetStartFlowCaptureOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=start_flow_capture_error_mapper,
            request_options=request_options,
        )

    async def start_flow_flush(
        self, x_amz_target: XAmzTargetStartFlowFlushOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, StartFlowFlushErrorBody]:
        """Begins the flushing of traffic from the firewall, according to the filters you define. When the operation
        starts, impacted flows are temporarily marked as timed out before the Suricata engine prunes, or flushes, the
        flows from the firewall table. While the flush completes, impacted flows are processed as midstream traffic.
        This may result in a temporary increase in midstream traffic metrics. We recommend that you double check your
        stream exception policy before you perform a flush operation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#StartFlowFlush"),
            headers=[
                param[XAmzTargetStartFlowFlushOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=start_flow_flush_error_mapper,
            request_options=request_options,
        )

    async def update_availability_zone_change_protection(
        self,
        x_amz_target: XAmzTargetUpdateAvailabilityZoneChangeProtectionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateAvailabilityZoneChangeProtectionErrorBody]:
        """Modifies the AvailabilityZoneChangeProtection setting for a transit gateway-attached firewall. When enabled,
        this setting prevents accidental changes to the firewall's Availability Zone configuration. This helps protect
        against disrupting traffic flow in production environments. When enabled, you must disable this protection
        before using AssociateAvailabilityZones or DisassociateAvailabilityZones to modify the firewall's Availability
        Zone configuration.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateAvailabilityZoneChangeProtection"),
            headers=[
                param[XAmzTargetUpdateAvailabilityZoneChangeProtectionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_availability_zone_change_protection_error_mapper,
            request_options=request_options,
        )

    async def update_firewall_analysis_settings(
        self,
        x_amz_target: XAmzTargetUpdateFirewallAnalysisSettingsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateFirewallAnalysisSettingsErrorBody]:
        """Enables specific types of firewall analysis on a specific firewall you define.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateFirewallAnalysisSettings"),
            headers=[
                param[XAmzTargetUpdateFirewallAnalysisSettingsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_firewall_analysis_settings_error_mapper,
            request_options=request_options,
        )

    async def update_proxy_rule_group_priorities(
        self,
        x_amz_target: XAmzTargetUpdateProxyRuleGroupPrioritiesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateProxyRuleGroupPrioritiesErrorBody]:
        """Updates proxy rule group priorities within a proxy configuration.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateProxyRuleGroupPriorities"),
            headers=[
                param[XAmzTargetUpdateProxyRuleGroupPrioritiesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_proxy_rule_group_priorities_error_mapper,
            request_options=request_options,
        )

    async def update_proxy_rule_priorities(
        self,
        x_amz_target: XAmzTargetUpdateProxyRulePrioritiesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateProxyRulePrioritiesErrorBody]:
        """Updates proxy rule priorities within a proxy rule group.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateProxyRulePriorities"),
            headers=[
                param[XAmzTargetUpdateProxyRulePrioritiesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_proxy_rule_priorities_error_mapper,
            request_options=request_options,
        )

    async def update_proxy_settings(
        self,
        x_amz_target: XAmzTargetUpdateProxySettingsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateProxySettingsErrorBody]:
        """Modifies the proxy listener configuration of a proxy mode firewall. Proxy mode firewalls are created with
        NoSourcePreservation set to TRUE. Use this operation to change the ports and protocols on which the firewall's
        proxy listens for traffic.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateProxySettings"),
            headers=[
                param[XAmzTargetUpdateProxySettingsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_proxy_settings_error_mapper,
            request_options=request_options,
        )
