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
from ..errors.associate_firewall_policy_error import (
    AssociateFirewallPolicyErrorBody,
    associate_firewall_policy_error_mapper,
)
from ..errors.associate_subnets_error import AssociateSubnetsErrorBody, associate_subnets_error_mapper
from ..errors.create_firewall_error import CreateFirewallErrorBody, create_firewall_error_mapper
from ..errors.create_firewall_policy_error import CreateFirewallPolicyErrorBody, create_firewall_policy_error_mapper
from ..errors.create_rule_group_error import CreateRuleGroupErrorBody, create_rule_group_error_mapper
from ..errors.create_tls_inspection_configuration_error import (
    CreateTlsInspectionConfigurationErrorBody,
    create_tls_inspection_configuration_error_mapper,
)
from ..errors.delete_firewall_error import DeleteFirewallErrorBody, delete_firewall_error_mapper
from ..errors.delete_firewall_policy_error import DeleteFirewallPolicyErrorBody, delete_firewall_policy_error_mapper
from ..errors.delete_resource_policy_error import DeleteResourcePolicyErrorBody, delete_resource_policy_error_mapper
from ..errors.delete_rule_group_error import DeleteRuleGroupErrorBody, delete_rule_group_error_mapper
from ..errors.delete_tls_inspection_configuration_error import (
    DeleteTlsInspectionConfigurationErrorBody,
    delete_tls_inspection_configuration_error_mapper,
)
from ..errors.describe_firewall_error import DescribeFirewallErrorBody, describe_firewall_error_mapper
from ..errors.describe_firewall_policy_error import (
    DescribeFirewallPolicyErrorBody,
    describe_firewall_policy_error_mapper,
)
from ..errors.describe_logging_configuration_error import (
    DescribeLoggingConfigurationErrorBody,
    describe_logging_configuration_error_mapper,
)
from ..errors.describe_resource_policy_error import (
    DescribeResourcePolicyErrorBody,
    describe_resource_policy_error_mapper,
)
from ..errors.describe_rule_group_error import DescribeRuleGroupErrorBody, describe_rule_group_error_mapper
from ..errors.describe_rule_group_metadata_error import (
    DescribeRuleGroupMetadataErrorBody,
    describe_rule_group_metadata_error_mapper,
)
from ..errors.describe_tls_inspection_configuration_error import (
    DescribeTlsInspectionConfigurationErrorBody,
    describe_tls_inspection_configuration_error_mapper,
)
from ..errors.disassociate_subnets_error import DisassociateSubnetsErrorBody, disassociate_subnets_error_mapper
from ..errors.list_firewall_policies_error import ListFirewallPoliciesErrorBody, list_firewall_policies_error_mapper
from ..errors.list_firewalls_error import ListFirewallsErrorBody, list_firewalls_error_mapper
from ..errors.list_rule_groups_error import ListRuleGroupsErrorBody, list_rule_groups_error_mapper
from ..errors.list_tags_for_resource_error import ListTagsForResourceErrorBody, list_tags_for_resource_error_mapper
from ..errors.list_tls_inspection_configurations_error import (
    ListTlsInspectionConfigurationsErrorBody,
    list_tls_inspection_configurations_error_mapper,
)
from ..errors.put_resource_policy_error import PutResourcePolicyErrorBody, put_resource_policy_error_mapper
from ..errors.tag_resource_error import TagResourceErrorBody, tag_resource_error_mapper
from ..errors.untag_resource_error import UntagResourceErrorBody, untag_resource_error_mapper
from ..errors.update_firewall_delete_protection_error import (
    UpdateFirewallDeleteProtectionErrorBody,
    update_firewall_delete_protection_error_mapper,
)
from ..errors.update_firewall_description_error import (
    UpdateFirewallDescriptionErrorBody,
    update_firewall_description_error_mapper,
)
from ..errors.update_firewall_encryption_configuration_error import (
    UpdateFirewallEncryptionConfigurationErrorBody,
    update_firewall_encryption_configuration_error_mapper,
)
from ..errors.update_firewall_policy_change_protection_error import (
    UpdateFirewallPolicyChangeProtectionErrorBody,
    update_firewall_policy_change_protection_error_mapper,
)
from ..errors.update_firewall_policy_error import UpdateFirewallPolicyErrorBody, update_firewall_policy_error_mapper
from ..errors.update_logging_configuration_error import (
    UpdateLoggingConfigurationErrorBody,
    update_logging_configuration_error_mapper,
)
from ..errors.update_rule_group_error import UpdateRuleGroupErrorBody, update_rule_group_error_mapper
from ..errors.update_subnet_change_protection_error import (
    UpdateSubnetChangeProtectionErrorBody,
    update_subnet_change_protection_error_mapper,
)
from ..errors.update_tls_inspection_configuration_error import (
    UpdateTlsInspectionConfigurationErrorBody,
    update_tls_inspection_configuration_error_mapper,
)
from ..models.enums.x_amz_target import XAmzTargetOrStr
from ..models.enums.x_amz_target_associate_subnets import XAmzTargetAssociateSubnetsOrStr
from ..models.enums.x_amz_target_create_firewall import XAmzTargetCreateFirewallOrStr
from ..models.enums.x_amz_target_create_firewall_policy import XAmzTargetCreateFirewallPolicyOrStr
from ..models.enums.x_amz_target_create_rule_group import XAmzTargetCreateRuleGroupOrStr
from ..models.enums.x_amz_target_create_tls_inspection_configuration import (
    XAmzTargetCreateTlsInspectionConfigurationOrStr,
)
from ..models.enums.x_amz_target_delete_firewall import XAmzTargetDeleteFirewallOrStr
from ..models.enums.x_amz_target_delete_firewall_policy import XAmzTargetDeleteFirewallPolicyOrStr
from ..models.enums.x_amz_target_delete_resource_policy import XAmzTargetDeleteResourcePolicyOrStr
from ..models.enums.x_amz_target_delete_rule_group import XAmzTargetDeleteRuleGroupOrStr
from ..models.enums.x_amz_target_delete_tls_inspection_configuration import (
    XAmzTargetDeleteTlsInspectionConfigurationOrStr,
)
from ..models.enums.x_amz_target_describe_firewall import XAmzTargetDescribeFirewallOrStr
from ..models.enums.x_amz_target_describe_firewall_policy import XAmzTargetDescribeFirewallPolicyOrStr
from ..models.enums.x_amz_target_describe_logging_configuration import XAmzTargetDescribeLoggingConfigurationOrStr
from ..models.enums.x_amz_target_describe_resource_policy import XAmzTargetDescribeResourcePolicyOrStr
from ..models.enums.x_amz_target_describe_rule_group import XAmzTargetDescribeRuleGroupOrStr
from ..models.enums.x_amz_target_describe_rule_group_metadata import XAmzTargetDescribeRuleGroupMetadataOrStr
from ..models.enums.x_amz_target_describe_tls_inspection_configuration import (
    XAmzTargetDescribeTlsInspectionConfigurationOrStr,
)
from ..models.enums.x_amz_target_disassociate_subnets import XAmzTargetDisassociateSubnetsOrStr
from ..models.enums.x_amz_target_list_firewall_policies import XAmzTargetListFirewallPoliciesOrStr
from ..models.enums.x_amz_target_list_firewalls import XAmzTargetListFirewallsOrStr
from ..models.enums.x_amz_target_list_rule_groups import XAmzTargetListRuleGroupsOrStr
from ..models.enums.x_amz_target_list_tags_for_resource import XAmzTargetListTagsForResourceOrStr
from ..models.enums.x_amz_target_list_tls_inspection_configurations import (
    XAmzTargetListTlsInspectionConfigurationsOrStr,
)
from ..models.enums.x_amz_target_put_resource_policy import XAmzTargetPutResourcePolicyOrStr
from ..models.enums.x_amz_target_tag_resource import XAmzTargetTagResourceOrStr
from ..models.enums.x_amz_target_untag_resource import XAmzTargetUntagResourceOrStr
from ..models.enums.x_amz_target_update_firewall_delete_protection import XAmzTargetUpdateFirewallDeleteProtectionOrStr
from ..models.enums.x_amz_target_update_firewall_description import XAmzTargetUpdateFirewallDescriptionOrStr
from ..models.enums.x_amz_target_update_firewall_encryption_configuration import (
    XAmzTargetUpdateFirewallEncryptionConfigurationOrStr,
)
from ..models.enums.x_amz_target_update_firewall_policy import XAmzTargetUpdateFirewallPolicyOrStr
from ..models.enums.x_amz_target_update_firewall_policy_change_protection import (
    XAmzTargetUpdateFirewallPolicyChangeProtectionOrStr,
)
from ..models.enums.x_amz_target_update_logging_configuration import XAmzTargetUpdateLoggingConfigurationOrStr
from ..models.enums.x_amz_target_update_rule_group import XAmzTargetUpdateRuleGroupOrStr
from ..models.enums.x_amz_target_update_subnet_change_protection import XAmzTargetUpdateSubnetChangeProtectionOrStr
from ..models.enums.x_amz_target_update_tls_inspection_configuration import (
    XAmzTargetUpdateTlsInspectionConfigurationOrStr,
)
from ..server.server import Server


class AwsNetworkFirewall:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = AwsNetworkFirewallWithRawResponse(client, server, auth)

    def associate_firewall_policy(
        self, x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Associates a FirewallPolicy to a Firewall. A firewall policy defines how to monitor and manage your VPC
        network traffic, using a collection of inspection rule groups and other settings. Each firewall requires one
        firewall policy association, and you can use the same firewall policy for multiple firewalls.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidOperationException; InvalidRequestException; InvalidTokenException;
                ResourceNotFoundException; ThrottlingException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.associate_firewall_policy(x_amz_target, request_options=request_options))

    def associate_subnets(
        self, x_amz_target: XAmzTargetAssociateSubnetsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Associates the specified subnets in the Amazon VPC to the firewall. You can specify one subnet for each of
        the Availability Zones that the VPC spans. This request creates an Network Firewall firewall endpoint in each of
        the subnets. To enable the firewall's protections, you must also modify the VPC's route tables for each subnet's
        Availability Zone, to redirect the traffic that's coming into and going out of the zone through the firewall
        endpoint.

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
        return unwrap(self._with_raw_response.associate_subnets(x_amz_target, request_options=request_options))

    def create_firewall(
        self, x_amz_target: XAmzTargetCreateFirewallOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Creates an Network Firewall Firewall and accompanying FirewallStatus for a VPC. The firewall defines the
        configuration settings for an Network Firewall firewall. The settings that you can define at creation include
        the firewall policy, the subnets in your VPC to use for the firewall endpoints, and any tags that are attached
        to the firewall Amazon Web Services resource. After you create a firewall, you can provide additional settings,
        like the logging configuration. To update the settings for a firewall, you use the operations that apply to the
        settings themselves, for example UpdateLoggingConfiguration, AssociateSubnets, and
        UpdateFirewallDeleteProtection. To manage a firewall's tags, use the standard Amazon Web Services resource
        tagging operations, ListTagsForResource, TagResource, and UntagResource. To retrieve information about
        firewalls, use ListFirewalls and DescribeFirewall. To generate a report on the last 30 days of traffic monitored
        by a firewall, use StartAnalysisReport.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InsufficientCapacityException; InternalServerError InvalidOperationException;
                InvalidRequestException; LimitExceededException; ThrottlingException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_firewall(x_amz_target, request_options=request_options))

    def create_firewall_policy(
        self, x_amz_target: XAmzTargetCreateFirewallPolicyOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Creates the firewall policy for the firewall according to the specifications. An Network Firewall firewall
        policy defines the behavior of a firewall, in a collection of stateless and stateful rule groups and other
        settings. You can use one firewall policy for multiple firewalls.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InsufficientCapacityException; InternalServerError InvalidOperationException;
                InvalidRequestException; LimitExceededException; ThrottlingException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_firewall_policy(x_amz_target, request_options=request_options))

    def create_rule_group(
        self, x_amz_target: XAmzTargetCreateRuleGroupOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Creates the specified stateless or stateful rule group, which includes the rules for network traffic
        inspection, a capacity setting, and tags. You provide your rule group specification in your request using either
        RuleGroup or Rules.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InsufficientCapacityException; InternalServerError InvalidRequestException;
                LimitExceededException; ThrottlingException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_rule_group(x_amz_target, request_options=request_options))

    def create_tls_inspection_configuration(
        self,
        x_amz_target: XAmzTargetCreateTlsInspectionConfigurationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates an Network Firewall TLS inspection configuration. Network Firewall uses TLS inspection configurations
        to decrypt your firewall's inbound and outbound SSL/TLS traffic. After decryption, Network Firewall inspects the
        traffic according to your firewall policy's stateful rules, and then re-encrypts it before sending it to its
        destination. You can enable inspection of your firewall's inbound traffic, outbound traffic, or both. To use TLS
        inspection with your firewall, you must first import or provision certificates using ACM, create a TLS
        inspection configuration, add that configuration to a new firewall policy, and then associate that policy with
        your firewall. To update the settings for a TLS inspection configuration, use UpdateTLSInspectionConfiguration.
        To manage a TLS inspection configuration's tags, use the standard Amazon Web Services resource tagging
        operations, ListTagsForResource, TagResource, and UntagResource. To retrieve information about TLS inspection
        configurations, use ListTLSInspectionConfigurations and DescribeTLSInspectionConfiguration. For more information
        about TLS inspection configurations, see Inspecting SSL/TLS traffic with TLS inspection configurations

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InsufficientCapacityException; InternalServerError InvalidRequestException;
                LimitExceededException; ThrottlingException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.create_tls_inspection_configuration(x_amz_target, request_options=request_options)
        )

    def delete_firewall(
        self, x_amz_target: XAmzTargetDeleteFirewallOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Deletes the specified Firewall and its FirewallStatus. This operation requires the firewall's
        DeleteProtection flag to be FALSE. You can't revert this operation. You can check whether a firewall is in use
        by reviewing the route tables for the Availability Zones where you have firewall subnet mappings. Retrieve the
        subnet mappings by calling DescribeFirewall. You define and update the route tables through Amazon VPC. As
        needed, update the route tables for the zones to remove the firewall endpoints. When the route tables no longer
        use the firewall endpoints, you can remove the firewall safely. To delete a firewall, remove the delete
        protection if you need to using UpdateFirewallDeleteProtection, then delete the firewall by calling
        DeleteFirewall.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidOperationException; InvalidRequestException; ResourceNotFoundException;
                ThrottlingException; UnsupportedOperationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_firewall(x_amz_target, request_options=request_options))

    def delete_firewall_policy(
        self, x_amz_target: XAmzTargetDeleteFirewallPolicyOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Deletes the specified FirewallPolicy.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidOperationException; InvalidRequestException; ResourceNotFoundException;
                ThrottlingException; UnsupportedOperationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_firewall_policy(x_amz_target, request_options=request_options))

    def delete_resource_policy(
        self, x_amz_target: XAmzTargetDeleteResourcePolicyOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Deletes a resource policy that you created in a PutResourcePolicy request.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidRequestException; InvalidResourcePolicyException;
                ResourceNotFoundException; ThrottlingException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_resource_policy(x_amz_target, request_options=request_options))

    def delete_rule_group(
        self, x_amz_target: XAmzTargetDeleteRuleGroupOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Deletes the specified RuleGroup.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidOperationException; InvalidRequestException; ResourceNotFoundException;
                ThrottlingException; UnsupportedOperationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_rule_group(x_amz_target, request_options=request_options))

    def delete_tls_inspection_configuration(
        self,
        x_amz_target: XAmzTargetDeleteTlsInspectionConfigurationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified TLSInspectionConfiguration.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidOperationException; InvalidRequestException; ResourceNotFoundException;
                ThrottlingException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.delete_tls_inspection_configuration(x_amz_target, request_options=request_options)
        )

    def describe_firewall(
        self, x_amz_target: XAmzTargetDescribeFirewallOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns the data objects for the specified firewall.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidRequestException; ResourceNotFoundException; ThrottlingException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_firewall(x_amz_target, request_options=request_options))

    def describe_firewall_policy(
        self,
        x_amz_target: XAmzTargetDescribeFirewallPolicyOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the data objects for the specified firewall policy.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidRequestException; ResourceNotFoundException; ThrottlingException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_firewall_policy(x_amz_target, request_options=request_options))

    def describe_logging_configuration(
        self,
        x_amz_target: XAmzTargetDescribeLoggingConfigurationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the logging configuration for the specified firewall.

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
            self._with_raw_response.describe_logging_configuration(x_amz_target, request_options=request_options)
        )

    def describe_resource_policy(
        self,
        x_amz_target: XAmzTargetDescribeResourcePolicyOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves a resource policy that you created in a PutResourcePolicy request.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidRequestException; ResourceNotFoundException; ThrottlingException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_resource_policy(x_amz_target, request_options=request_options))

    def describe_rule_group(
        self, x_amz_target: XAmzTargetDescribeRuleGroupOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns the data objects for the specified rule group.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidRequestException; ResourceNotFoundException; ThrottlingException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_rule_group(x_amz_target, request_options=request_options))

    def describe_rule_group_metadata(
        self,
        x_amz_target: XAmzTargetDescribeRuleGroupMetadataOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """High-level information about a rule group, returned by operations like create and describe. You can use the
        information provided in the metadata to retrieve and manage a rule group. You can retrieve all objects for a
        rule group by calling DescribeRuleGroup.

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
            self._with_raw_response.describe_rule_group_metadata(x_amz_target, request_options=request_options)
        )

    def describe_tls_inspection_configuration(
        self,
        x_amz_target: XAmzTargetDescribeTlsInspectionConfigurationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the data objects for the specified TLS inspection configuration.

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
            self._with_raw_response.describe_tls_inspection_configuration(x_amz_target, request_options=request_options)
        )

    def disassociate_subnets(
        self, x_amz_target: XAmzTargetDisassociateSubnetsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Removes the specified subnet associations from the firewall. This removes the firewall endpoints from the
        subnets and removes any network filtering protections that the endpoints were providing.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidOperationException; InvalidRequestException; InvalidTokenException;
                ResourceNotFoundException; ThrottlingException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.disassociate_subnets(x_amz_target, request_options=request_options))

    def list_firewall_policies(
        self, x_amz_target: XAmzTargetListFirewallPoliciesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Retrieves the metadata for the firewall policies that you have defined. Depending on your setting for max
        results and the number of firewall policies, a single call might not return the full list.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidRequestException; ThrottlingException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_firewall_policies(x_amz_target, request_options=request_options))

    def list_firewalls(
        self, x_amz_target: XAmzTargetListFirewallsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Retrieves the metadata for the firewalls that you have defined. If you provide VPC identifiers in your
        request, this returns only the firewalls for those VPCs. Depending on your setting for max results and the
        number of firewalls, a single call might not return the full list.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidRequestException; ThrottlingException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_firewalls(x_amz_target, request_options=request_options))

    def list_rule_groups(
        self, x_amz_target: XAmzTargetListRuleGroupsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Retrieves the metadata for the rule groups that you have defined. Depending on your setting for max results
        and the number of rule groups, a single call might not return the full list.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidRequestException; ThrottlingException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_rule_groups(x_amz_target, request_options=request_options))

    def list_tls_inspection_configurations(
        self,
        x_amz_target: XAmzTargetListTlsInspectionConfigurationsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves the metadata for the TLS inspection configurations that you have defined. Depending on your setting
        for max results and the number of TLS inspection configurations, a single call might not return the full list.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidRequestException; ThrottlingException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.list_tls_inspection_configurations(x_amz_target, request_options=request_options)
        )

    def list_tags_for_resource(
        self, x_amz_target: XAmzTargetListTagsForResourceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Retrieves the tags associated with the specified resource. Tags are key:value pairs that you can use to
        categorize and manage your resources, for purposes like billing. For example, you might set the tag key to
        "customer" and the value to the customer name or ID. You can specify one or more tags to add to each Amazon Web
        Services resource, up to 50 tags for a resource. You can tag the Amazon Web Services resources that you manage
        through Network Firewall: firewalls, firewall policies, and rule groups.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidRequestException; ResourceNotFoundException; ThrottlingException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_tags_for_resource(x_amz_target, request_options=request_options))

    def put_resource_policy(
        self, x_amz_target: XAmzTargetPutResourcePolicyOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Creates or updates an IAM policy for your rule group, firewall policy, or firewall. Use this to share these
        resources between accounts. This operation works in conjunction with the Amazon Web Services Resource Access
        Manager (RAM) service to manage resource sharing for Network Firewall. For information about using sharing with
        Network Firewall resources, see Sharing Network Firewall resources in the Network Firewall Developer Guide. Use
        this operation to create or update a resource policy for your Network Firewall rule group, firewall policy, or
        firewall. In the resource policy, you specify the accounts that you want to share the Network Firewall resource
        with and the operations that you want the accounts to be able to perform. When you add an account in the
        resource policy, you then run the following Resource Access Manager (RAM) operations to access and accept the
        shared resource. GetResourceShareInvitations - Returns the Amazon Resource Names (ARNs) of the resource share
        invitations. AcceptResourceShareInvitation - Accepts the share invitation for a specified resource share. For
        additional information about resource sharing using RAM, see Resource Access Manager User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidRequestException; InvalidResourcePolicyException;
                ResourceNotFoundException; ThrottlingException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.put_resource_policy(x_amz_target, request_options=request_options))

    def tag_resource(
        self, x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Adds the specified tags to the specified resource. Tags are key:value pairs that you can use to categorize
        and manage your resources, for purposes like billing. For example, you might set the tag key to "customer" and
        the value to the customer name or ID. You can specify one or more tags to add to each Amazon Web Services
        resource, up to 50 tags for a resource. You can tag the Amazon Web Services resources that you manage through
        Network Firewall: firewalls, firewall policies, and rule groups.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidRequestException; ResourceNotFoundException; ThrottlingException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.tag_resource(x_amz_target, request_options=request_options))

    def untag_resource(
        self, x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Removes the tags with the specified keys from the specified resource. Tags are key:value pairs that you can
        use to categorize and manage your resources, for purposes like billing. For example, you might set the tag key
        to "customer" and the value to the customer name or ID. You can specify one or more tags to add to each Amazon
        Web Services resource, up to 50 tags for a resource. You can manage tags for the Amazon Web Services resources
        that you manage through Network Firewall: firewalls, firewall policies, and rule groups.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidRequestException; ResourceNotFoundException; ThrottlingException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.untag_resource(x_amz_target, request_options=request_options))

    def update_firewall_delete_protection(
        self,
        x_amz_target: XAmzTargetUpdateFirewallDeleteProtectionOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Modifies the flag, DeleteProtection, which indicates whether it is possible to delete the firewall. If the
        flag is set to TRUE, the firewall is protected against deletion. This setting helps protect against accidentally
        deleting a firewall that's in use.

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
            self._with_raw_response.update_firewall_delete_protection(x_amz_target, request_options=request_options)
        )

    def update_firewall_description(
        self,
        x_amz_target: XAmzTargetUpdateFirewallDescriptionOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Modifies the description for the specified firewall. Use the description to help you identify the firewall
        when you're working with it.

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
            self._with_raw_response.update_firewall_description(x_amz_target, request_options=request_options)
        )

    def update_firewall_encryption_configuration(
        self,
        x_amz_target: XAmzTargetUpdateFirewallEncryptionConfigurationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """A complex type that contains settings for encryption of your firewall resources.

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
            self._with_raw_response.update_firewall_encryption_configuration(
                x_amz_target, request_options=request_options
            ),
        )

    def update_firewall_policy(
        self, x_amz_target: XAmzTargetUpdateFirewallPolicyOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Updates the properties of the specified firewall policy.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidOperationException; InvalidRequestException; InvalidTokenException;
                ResourceNotFoundException; ThrottlingException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.update_firewall_policy(x_amz_target, request_options=request_options))

    def update_firewall_policy_change_protection(
        self,
        x_amz_target: XAmzTargetUpdateFirewallPolicyChangeProtectionOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Modifies the flag, ChangeProtection, which indicates whether it is possible to change the firewall. If the
        flag is set to TRUE, the firewall is protected from changes. This setting helps protect against accidentally
        changing a firewall that's in use.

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
            self._with_raw_response.update_firewall_policy_change_protection(
                x_amz_target, request_options=request_options
            ),
        )

    def update_logging_configuration(
        self,
        x_amz_target: XAmzTargetUpdateLoggingConfigurationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Sets the logging configuration for the specified firewall. To change the logging configuration, retrieve the
        LoggingConfiguration by calling DescribeLoggingConfiguration, then change it and provide the modified object to
        this update call. You must change the logging configuration one LogDestinationConfig at a time inside the
        retrieved LoggingConfiguration object. You can perform only one of the following actions in any call to
        UpdateLoggingConfiguration: Create a new log destination object by adding a single LogDestinationConfig array
        element to LogDestinationConfigs. Delete a log destination object by removing a single LogDestinationConfig
        array element from LogDestinationConfigs. Change the LogDestination setting in a single LogDestinationConfig
        array element. You can't change the LogDestinationType or LogType in a LogDestinationConfig. To change these
        settings, delete the existing LogDestinationConfig object and create a new one, using two separate calls to this
        update operation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidRequestException; InvalidTokenException;
                LogDestinationPermissionException; ResourceNotFoundException; ThrottlingException ``error`` is
                ``RawError``."""
        return unwrap(
            self._with_raw_response.update_logging_configuration(x_amz_target, request_options=request_options)
        )

    def update_rule_group(
        self, x_amz_target: XAmzTargetUpdateRuleGroupOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Updates the rule settings for the specified rule group. You use a rule group by reference in one or more
        firewall policies. When you modify a rule group, you modify all firewall policies that use the rule group. To
        update a rule group, first call DescribeRuleGroup to retrieve the current RuleGroup object, update the object as
        needed, and then provide the updated object to this call.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidRequestException; InvalidTokenException; ResourceNotFoundException;
                ThrottlingException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.update_rule_group(x_amz_target, request_options=request_options))

    def update_subnet_change_protection(
        self,
        x_amz_target: XAmzTargetUpdateSubnetChangeProtectionOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Send a ``POST`` request.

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
            self._with_raw_response.update_subnet_change_protection(x_amz_target, request_options=request_options)
        )

    def update_tls_inspection_configuration(
        self,
        x_amz_target: XAmzTargetUpdateTlsInspectionConfigurationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Updates the TLS inspection configuration settings for the specified TLS inspection configuration. You use a
        TLS inspection configuration by referencing it in one or more firewall policies. When you modify a TLS
        inspection configuration, you modify all firewall policies that use the TLS inspection configuration. To update
        a TLS inspection configuration, first call DescribeTLSInspectionConfiguration to retrieve the current
        TLSInspectionConfiguration object, update the object as needed, and then provide the updated object to this
        call.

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
            self._with_raw_response.update_tls_inspection_configuration(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AwsNetworkFirewallWithRawResponse:
        return self._with_raw_response


class AsyncAwsNetworkFirewall:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncAwsNetworkFirewallWithRawResponse(client, server, auth)

    async def associate_firewall_policy(
        self, x_amz_target: XAmzTargetOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Associates a FirewallPolicy to a Firewall. A firewall policy defines how to monitor and manage your VPC
        network traffic, using a collection of inspection rule groups and other settings. Each firewall requires one
        firewall policy association, and you can use the same firewall policy for multiple firewalls.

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
            await self._with_raw_response.associate_firewall_policy(x_amz_target, request_options=request_options)
        )

    async def associate_subnets(
        self, x_amz_target: XAmzTargetAssociateSubnetsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Associates the specified subnets in the Amazon VPC to the firewall. You can specify one subnet for each of
        the Availability Zones that the VPC spans. This request creates an Network Firewall firewall endpoint in each of
        the subnets. To enable the firewall's protections, you must also modify the VPC's route tables for each subnet's
        Availability Zone, to redirect the traffic that's coming into and going out of the zone through the firewall
        endpoint.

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
        return unwrap(await self._with_raw_response.associate_subnets(x_amz_target, request_options=request_options))

    async def create_firewall(
        self, x_amz_target: XAmzTargetCreateFirewallOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Creates an Network Firewall Firewall and accompanying FirewallStatus for a VPC. The firewall defines the
        configuration settings for an Network Firewall firewall. The settings that you can define at creation include
        the firewall policy, the subnets in your VPC to use for the firewall endpoints, and any tags that are attached
        to the firewall Amazon Web Services resource. After you create a firewall, you can provide additional settings,
        like the logging configuration. To update the settings for a firewall, you use the operations that apply to the
        settings themselves, for example UpdateLoggingConfiguration, AssociateSubnets, and
        UpdateFirewallDeleteProtection. To manage a firewall's tags, use the standard Amazon Web Services resource
        tagging operations, ListTagsForResource, TagResource, and UntagResource. To retrieve information about
        firewalls, use ListFirewalls and DescribeFirewall. To generate a report on the last 30 days of traffic monitored
        by a firewall, use StartAnalysisReport.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InsufficientCapacityException; InternalServerError InvalidOperationException;
                InvalidRequestException; LimitExceededException; ThrottlingException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_firewall(x_amz_target, request_options=request_options))

    async def create_firewall_policy(
        self,
        x_amz_target: XAmzTargetCreateFirewallPolicyOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates the firewall policy for the firewall according to the specifications. An Network Firewall firewall
        policy defines the behavior of a firewall, in a collection of stateless and stateful rule groups and other
        settings. You can use one firewall policy for multiple firewalls.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InsufficientCapacityException; InternalServerError InvalidOperationException;
                InvalidRequestException; LimitExceededException; ThrottlingException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.create_firewall_policy(x_amz_target, request_options=request_options)
        )

    async def create_rule_group(
        self, x_amz_target: XAmzTargetCreateRuleGroupOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Creates the specified stateless or stateful rule group, which includes the rules for network traffic
        inspection, a capacity setting, and tags. You provide your rule group specification in your request using either
        RuleGroup or Rules.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InsufficientCapacityException; InternalServerError InvalidRequestException;
                LimitExceededException; ThrottlingException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_rule_group(x_amz_target, request_options=request_options))

    async def create_tls_inspection_configuration(
        self,
        x_amz_target: XAmzTargetCreateTlsInspectionConfigurationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates an Network Firewall TLS inspection configuration. Network Firewall uses TLS inspection configurations
        to decrypt your firewall's inbound and outbound SSL/TLS traffic. After decryption, Network Firewall inspects the
        traffic according to your firewall policy's stateful rules, and then re-encrypts it before sending it to its
        destination. You can enable inspection of your firewall's inbound traffic, outbound traffic, or both. To use TLS
        inspection with your firewall, you must first import or provision certificates using ACM, create a TLS
        inspection configuration, add that configuration to a new firewall policy, and then associate that policy with
        your firewall. To update the settings for a TLS inspection configuration, use UpdateTLSInspectionConfiguration.
        To manage a TLS inspection configuration's tags, use the standard Amazon Web Services resource tagging
        operations, ListTagsForResource, TagResource, and UntagResource. To retrieve information about TLS inspection
        configurations, use ListTLSInspectionConfigurations and DescribeTLSInspectionConfiguration. For more information
        about TLS inspection configurations, see Inspecting SSL/TLS traffic with TLS inspection configurations

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InsufficientCapacityException; InternalServerError InvalidRequestException;
                LimitExceededException; ThrottlingException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.create_tls_inspection_configuration(
                x_amz_target, request_options=request_options
            ),
        )

    async def delete_firewall(
        self, x_amz_target: XAmzTargetDeleteFirewallOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Deletes the specified Firewall and its FirewallStatus. This operation requires the firewall's
        DeleteProtection flag to be FALSE. You can't revert this operation. You can check whether a firewall is in use
        by reviewing the route tables for the Availability Zones where you have firewall subnet mappings. Retrieve the
        subnet mappings by calling DescribeFirewall. You define and update the route tables through Amazon VPC. As
        needed, update the route tables for the zones to remove the firewall endpoints. When the route tables no longer
        use the firewall endpoints, you can remove the firewall safely. To delete a firewall, remove the delete
        protection if you need to using UpdateFirewallDeleteProtection, then delete the firewall by calling
        DeleteFirewall.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidOperationException; InvalidRequestException; ResourceNotFoundException;
                ThrottlingException; UnsupportedOperationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_firewall(x_amz_target, request_options=request_options))

    async def delete_firewall_policy(
        self,
        x_amz_target: XAmzTargetDeleteFirewallPolicyOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified FirewallPolicy.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidOperationException; InvalidRequestException; ResourceNotFoundException;
                ThrottlingException; UnsupportedOperationException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.delete_firewall_policy(x_amz_target, request_options=request_options)
        )

    async def delete_resource_policy(
        self,
        x_amz_target: XAmzTargetDeleteResourcePolicyOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a resource policy that you created in a PutResourcePolicy request.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidRequestException; InvalidResourcePolicyException;
                ResourceNotFoundException; ThrottlingException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.delete_resource_policy(x_amz_target, request_options=request_options)
        )

    async def delete_rule_group(
        self, x_amz_target: XAmzTargetDeleteRuleGroupOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Deletes the specified RuleGroup.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidOperationException; InvalidRequestException; ResourceNotFoundException;
                ThrottlingException; UnsupportedOperationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_rule_group(x_amz_target, request_options=request_options))

    async def delete_tls_inspection_configuration(
        self,
        x_amz_target: XAmzTargetDeleteTlsInspectionConfigurationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified TLSInspectionConfiguration.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidOperationException; InvalidRequestException; ResourceNotFoundException;
                ThrottlingException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.delete_tls_inspection_configuration(
                x_amz_target, request_options=request_options
            ),
        )

    async def describe_firewall(
        self, x_amz_target: XAmzTargetDescribeFirewallOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Returns the data objects for the specified firewall.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidRequestException; ResourceNotFoundException; ThrottlingException
                ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_firewall(x_amz_target, request_options=request_options))

    async def describe_firewall_policy(
        self,
        x_amz_target: XAmzTargetDescribeFirewallPolicyOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the data objects for the specified firewall policy.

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
            await self._with_raw_response.describe_firewall_policy(x_amz_target, request_options=request_options)
        )

    async def describe_logging_configuration(
        self,
        x_amz_target: XAmzTargetDescribeLoggingConfigurationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the logging configuration for the specified firewall.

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
            await self._with_raw_response.describe_logging_configuration(x_amz_target, request_options=request_options)
        )

    async def describe_resource_policy(
        self,
        x_amz_target: XAmzTargetDescribeResourcePolicyOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves a resource policy that you created in a PutResourcePolicy request.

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
            await self._with_raw_response.describe_resource_policy(x_amz_target, request_options=request_options)
        )

    async def describe_rule_group(
        self,
        x_amz_target: XAmzTargetDescribeRuleGroupOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the data objects for the specified rule group.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidRequestException; ResourceNotFoundException; ThrottlingException
                ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_rule_group(x_amz_target, request_options=request_options))

    async def describe_rule_group_metadata(
        self,
        x_amz_target: XAmzTargetDescribeRuleGroupMetadataOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """High-level information about a rule group, returned by operations like create and describe. You can use the
        information provided in the metadata to retrieve and manage a rule group. You can retrieve all objects for a
        rule group by calling DescribeRuleGroup.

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
            await self._with_raw_response.describe_rule_group_metadata(x_amz_target, request_options=request_options)
        )

    async def describe_tls_inspection_configuration(
        self,
        x_amz_target: XAmzTargetDescribeTlsInspectionConfigurationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the data objects for the specified TLS inspection configuration.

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
            await self._with_raw_response.describe_tls_inspection_configuration(
                x_amz_target, request_options=request_options
            ),
        )

    async def disassociate_subnets(
        self,
        x_amz_target: XAmzTargetDisassociateSubnetsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Removes the specified subnet associations from the firewall. This removes the firewall endpoints from the
        subnets and removes any network filtering protections that the endpoints were providing.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidOperationException; InvalidRequestException; InvalidTokenException;
                ResourceNotFoundException; ThrottlingException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.disassociate_subnets(x_amz_target, request_options=request_options))

    async def list_firewall_policies(
        self,
        x_amz_target: XAmzTargetListFirewallPoliciesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves the metadata for the firewall policies that you have defined. Depending on your setting for max
        results and the number of firewall policies, a single call might not return the full list.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidRequestException; ThrottlingException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_firewall_policies(x_amz_target, request_options=request_options)
        )

    async def list_firewalls(
        self, x_amz_target: XAmzTargetListFirewallsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Retrieves the metadata for the firewalls that you have defined. If you provide VPC identifiers in your
        request, this returns only the firewalls for those VPCs. Depending on your setting for max results and the
        number of firewalls, a single call might not return the full list.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidRequestException; ThrottlingException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.list_firewalls(x_amz_target, request_options=request_options))

    async def list_rule_groups(
        self, x_amz_target: XAmzTargetListRuleGroupsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Retrieves the metadata for the rule groups that you have defined. Depending on your setting for max results
        and the number of rule groups, a single call might not return the full list.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidRequestException; ThrottlingException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.list_rule_groups(x_amz_target, request_options=request_options))

    async def list_tls_inspection_configurations(
        self,
        x_amz_target: XAmzTargetListTlsInspectionConfigurationsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves the metadata for the TLS inspection configurations that you have defined. Depending on your setting
        for max results and the number of TLS inspection configurations, a single call might not return the full list.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidRequestException; ThrottlingException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_tls_inspection_configurations(
                x_amz_target, request_options=request_options
            ),
        )

    async def list_tags_for_resource(
        self,
        x_amz_target: XAmzTargetListTagsForResourceOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves the tags associated with the specified resource. Tags are key:value pairs that you can use to
        categorize and manage your resources, for purposes like billing. For example, you might set the tag key to
        "customer" and the value to the customer name or ID. You can specify one or more tags to add to each Amazon Web
        Services resource, up to 50 tags for a resource. You can tag the Amazon Web Services resources that you manage
        through Network Firewall: firewalls, firewall policies, and rule groups.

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
            await self._with_raw_response.list_tags_for_resource(x_amz_target, request_options=request_options)
        )

    async def put_resource_policy(
        self,
        x_amz_target: XAmzTargetPutResourcePolicyOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates or updates an IAM policy for your rule group, firewall policy, or firewall. Use this to share these
        resources between accounts. This operation works in conjunction with the Amazon Web Services Resource Access
        Manager (RAM) service to manage resource sharing for Network Firewall. For information about using sharing with
        Network Firewall resources, see Sharing Network Firewall resources in the Network Firewall Developer Guide. Use
        this operation to create or update a resource policy for your Network Firewall rule group, firewall policy, or
        firewall. In the resource policy, you specify the accounts that you want to share the Network Firewall resource
        with and the operations that you want the accounts to be able to perform. When you add an account in the
        resource policy, you then run the following Resource Access Manager (RAM) operations to access and accept the
        shared resource. GetResourceShareInvitations - Returns the Amazon Resource Names (ARNs) of the resource share
        invitations. AcceptResourceShareInvitation - Accepts the share invitation for a specified resource share. For
        additional information about resource sharing using RAM, see Resource Access Manager User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidRequestException; InvalidResourcePolicyException;
                ResourceNotFoundException; ThrottlingException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.put_resource_policy(x_amz_target, request_options=request_options))

    async def tag_resource(
        self, x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Adds the specified tags to the specified resource. Tags are key:value pairs that you can use to categorize
        and manage your resources, for purposes like billing. For example, you might set the tag key to "customer" and
        the value to the customer name or ID. You can specify one or more tags to add to each Amazon Web Services
        resource, up to 50 tags for a resource. You can tag the Amazon Web Services resources that you manage through
        Network Firewall: firewalls, firewall policies, and rule groups.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidRequestException; ResourceNotFoundException; ThrottlingException
                ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.tag_resource(x_amz_target, request_options=request_options))

    async def untag_resource(
        self, x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Removes the tags with the specified keys from the specified resource. Tags are key:value pairs that you can
        use to categorize and manage your resources, for purposes like billing. For example, you might set the tag key
        to "customer" and the value to the customer name or ID. You can specify one or more tags to add to each Amazon
        Web Services resource, up to 50 tags for a resource. You can manage tags for the Amazon Web Services resources
        that you manage through Network Firewall: firewalls, firewall policies, and rule groups.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidRequestException; ResourceNotFoundException; ThrottlingException
                ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.untag_resource(x_amz_target, request_options=request_options))

    async def update_firewall_delete_protection(
        self,
        x_amz_target: XAmzTargetUpdateFirewallDeleteProtectionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Modifies the flag, DeleteProtection, which indicates whether it is possible to delete the firewall. If the
        flag is set to TRUE, the firewall is protected against deletion. This setting helps protect against accidentally
        deleting a firewall that's in use.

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
            await self._with_raw_response.update_firewall_delete_protection(
                x_amz_target, request_options=request_options
            ),
        )

    async def update_firewall_description(
        self,
        x_amz_target: XAmzTargetUpdateFirewallDescriptionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Modifies the description for the specified firewall. Use the description to help you identify the firewall
        when you're working with it.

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
            await self._with_raw_response.update_firewall_description(x_amz_target, request_options=request_options)
        )

    async def update_firewall_encryption_configuration(
        self,
        x_amz_target: XAmzTargetUpdateFirewallEncryptionConfigurationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """A complex type that contains settings for encryption of your firewall resources.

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
            await self._with_raw_response.update_firewall_encryption_configuration(
                x_amz_target, request_options=request_options
            ),
        )

    async def update_firewall_policy(
        self,
        x_amz_target: XAmzTargetUpdateFirewallPolicyOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Updates the properties of the specified firewall policy.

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
            await self._with_raw_response.update_firewall_policy(x_amz_target, request_options=request_options)
        )

    async def update_firewall_policy_change_protection(
        self,
        x_amz_target: XAmzTargetUpdateFirewallPolicyChangeProtectionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Modifies the flag, ChangeProtection, which indicates whether it is possible to change the firewall. If the
        flag is set to TRUE, the firewall is protected from changes. This setting helps protect against accidentally
        changing a firewall that's in use.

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
            await self._with_raw_response.update_firewall_policy_change_protection(
                x_amz_target, request_options=request_options
            ),
        )

    async def update_logging_configuration(
        self,
        x_amz_target: XAmzTargetUpdateLoggingConfigurationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Sets the logging configuration for the specified firewall. To change the logging configuration, retrieve the
        LoggingConfiguration by calling DescribeLoggingConfiguration, then change it and provide the modified object to
        this update call. You must change the logging configuration one LogDestinationConfig at a time inside the
        retrieved LoggingConfiguration object. You can perform only one of the following actions in any call to
        UpdateLoggingConfiguration: Create a new log destination object by adding a single LogDestinationConfig array
        element to LogDestinationConfigs. Delete a log destination object by removing a single LogDestinationConfig
        array element from LogDestinationConfigs. Change the LogDestination setting in a single LogDestinationConfig
        array element. You can't change the LogDestinationType or LogType in a LogDestinationConfig. To change these
        settings, delete the existing LogDestinationConfig object and create a new one, using two separate calls to this
        update operation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidRequestException; InvalidTokenException;
                LogDestinationPermissionException; ResourceNotFoundException; ThrottlingException ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.update_logging_configuration(x_amz_target, request_options=request_options)
        )

    async def update_rule_group(
        self, x_amz_target: XAmzTargetUpdateRuleGroupOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Updates the rule settings for the specified rule group. You use a rule group by reference in one or more
        firewall policies. When you modify a rule group, you modify all firewall policies that use the rule group. To
        update a rule group, first call DescribeRuleGroup to retrieve the current RuleGroup object, update the object as
        needed, and then provide the updated object to this call.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidRequestException; InvalidTokenException; ResourceNotFoundException;
                ThrottlingException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.update_rule_group(x_amz_target, request_options=request_options))

    async def update_subnet_change_protection(
        self,
        x_amz_target: XAmzTargetUpdateSubnetChangeProtectionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Send a ``POST`` request.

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
            await self._with_raw_response.update_subnet_change_protection(x_amz_target, request_options=request_options)
        )

    async def update_tls_inspection_configuration(
        self,
        x_amz_target: XAmzTargetUpdateTlsInspectionConfigurationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Updates the TLS inspection configuration settings for the specified TLS inspection configuration. You use a
        TLS inspection configuration by referencing it in one or more firewall policies. When you modify a TLS
        inspection configuration, you modify all firewall policies that use the TLS inspection configuration. To update
        a TLS inspection configuration, first call DescribeTLSInspectionConfiguration to retrieve the current
        TLSInspectionConfiguration object, update the object as needed, and then provide the updated object to this
        call.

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
            await self._with_raw_response.update_tls_inspection_configuration(
                x_amz_target, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncAwsNetworkFirewallWithRawResponse:
        return self._with_raw_response


class AwsNetworkFirewallWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def associate_firewall_policy(
        self, x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, AssociateFirewallPolicyErrorBody]:
        """Associates a FirewallPolicy to a Firewall. A firewall policy defines how to monitor and manage your VPC
        network traffic, using a collection of inspection rule groups and other settings. Each firewall requires one
        firewall policy association, and you can use the same firewall policy for multiple firewalls.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#AssociateFirewallPolicy"),
            headers=[param[XAmzTargetOrStr]("X-Amz-Target", x_amz_target), param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=associate_firewall_policy_error_mapper,
            request_options=request_options,
        )

    def associate_subnets(
        self, x_amz_target: XAmzTargetAssociateSubnetsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, AssociateSubnetsErrorBody]:
        """Associates the specified subnets in the Amazon VPC to the firewall. You can specify one subnet for each of
        the Availability Zones that the VPC spans. This request creates an Network Firewall firewall endpoint in each of
        the subnets. To enable the firewall's protections, you must also modify the VPC's route tables for each subnet's
        Availability Zone, to redirect the traffic that's coming into and going out of the zone through the firewall
        endpoint.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#AssociateSubnets"),
            headers=[
                param[XAmzTargetAssociateSubnetsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=associate_subnets_error_mapper,
            request_options=request_options,
        )

    def create_firewall(
        self, x_amz_target: XAmzTargetCreateFirewallOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, CreateFirewallErrorBody]:
        """Creates an Network Firewall Firewall and accompanying FirewallStatus for a VPC. The firewall defines the
        configuration settings for an Network Firewall firewall. The settings that you can define at creation include
        the firewall policy, the subnets in your VPC to use for the firewall endpoints, and any tags that are attached
        to the firewall Amazon Web Services resource. After you create a firewall, you can provide additional settings,
        like the logging configuration. To update the settings for a firewall, you use the operations that apply to the
        settings themselves, for example UpdateLoggingConfiguration, AssociateSubnets, and
        UpdateFirewallDeleteProtection. To manage a firewall's tags, use the standard Amazon Web Services resource
        tagging operations, ListTagsForResource, TagResource, and UntagResource. To retrieve information about
        firewalls, use ListFirewalls and DescribeFirewall. To generate a report on the last 30 days of traffic monitored
        by a firewall, use StartAnalysisReport.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateFirewall"),
            headers=[
                param[XAmzTargetCreateFirewallOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_firewall_error_mapper,
            request_options=request_options,
        )

    def create_firewall_policy(
        self, x_amz_target: XAmzTargetCreateFirewallPolicyOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, CreateFirewallPolicyErrorBody]:
        """Creates the firewall policy for the firewall according to the specifications. An Network Firewall firewall
        policy defines the behavior of a firewall, in a collection of stateless and stateful rule groups and other
        settings. You can use one firewall policy for multiple firewalls.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateFirewallPolicy"),
            headers=[
                param[XAmzTargetCreateFirewallPolicyOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_firewall_policy_error_mapper,
            request_options=request_options,
        )

    def create_rule_group(
        self, x_amz_target: XAmzTargetCreateRuleGroupOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, CreateRuleGroupErrorBody]:
        """Creates the specified stateless or stateful rule group, which includes the rules for network traffic
        inspection, a capacity setting, and tags. You provide your rule group specification in your request using either
        RuleGroup or Rules.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateRuleGroup"),
            headers=[
                param[XAmzTargetCreateRuleGroupOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_rule_group_error_mapper,
            request_options=request_options,
        )

    def create_tls_inspection_configuration(
        self,
        x_amz_target: XAmzTargetCreateTlsInspectionConfigurationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateTlsInspectionConfigurationErrorBody]:
        """Creates an Network Firewall TLS inspection configuration. Network Firewall uses TLS inspection configurations
        to decrypt your firewall's inbound and outbound SSL/TLS traffic. After decryption, Network Firewall inspects the
        traffic according to your firewall policy's stateful rules, and then re-encrypts it before sending it to its
        destination. You can enable inspection of your firewall's inbound traffic, outbound traffic, or both. To use TLS
        inspection with your firewall, you must first import or provision certificates using ACM, create a TLS
        inspection configuration, add that configuration to a new firewall policy, and then associate that policy with
        your firewall. To update the settings for a TLS inspection configuration, use UpdateTLSInspectionConfiguration.
        To manage a TLS inspection configuration's tags, use the standard Amazon Web Services resource tagging
        operations, ListTagsForResource, TagResource, and UntagResource. To retrieve information about TLS inspection
        configurations, use ListTLSInspectionConfigurations and DescribeTLSInspectionConfiguration. For more information
        about TLS inspection configurations, see Inspecting SSL/TLS traffic with TLS inspection configurations

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateTLSInspectionConfiguration"),
            headers=[
                param[XAmzTargetCreateTlsInspectionConfigurationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_tls_inspection_configuration_error_mapper,
            request_options=request_options,
        )

    def delete_firewall(
        self, x_amz_target: XAmzTargetDeleteFirewallOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteFirewallErrorBody]:
        """Deletes the specified Firewall and its FirewallStatus. This operation requires the firewall's
        DeleteProtection flag to be FALSE. You can't revert this operation. You can check whether a firewall is in use
        by reviewing the route tables for the Availability Zones where you have firewall subnet mappings. Retrieve the
        subnet mappings by calling DescribeFirewall. You define and update the route tables through Amazon VPC. As
        needed, update the route tables for the zones to remove the firewall endpoints. When the route tables no longer
        use the firewall endpoints, you can remove the firewall safely. To delete a firewall, remove the delete
        protection if you need to using UpdateFirewallDeleteProtection, then delete the firewall by calling
        DeleteFirewall.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteFirewall"),
            headers=[
                param[XAmzTargetDeleteFirewallOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_firewall_error_mapper,
            request_options=request_options,
        )

    def delete_firewall_policy(
        self, x_amz_target: XAmzTargetDeleteFirewallPolicyOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteFirewallPolicyErrorBody]:
        """Deletes the specified FirewallPolicy.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteFirewallPolicy"),
            headers=[
                param[XAmzTargetDeleteFirewallPolicyOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_firewall_policy_error_mapper,
            request_options=request_options,
        )

    def delete_resource_policy(
        self, x_amz_target: XAmzTargetDeleteResourcePolicyOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteResourcePolicyErrorBody]:
        """Deletes a resource policy that you created in a PutResourcePolicy request.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteResourcePolicy"),
            headers=[
                param[XAmzTargetDeleteResourcePolicyOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_resource_policy_error_mapper,
            request_options=request_options,
        )

    def delete_rule_group(
        self, x_amz_target: XAmzTargetDeleteRuleGroupOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteRuleGroupErrorBody]:
        """Deletes the specified RuleGroup.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteRuleGroup"),
            headers=[
                param[XAmzTargetDeleteRuleGroupOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_rule_group_error_mapper,
            request_options=request_options,
        )

    def delete_tls_inspection_configuration(
        self,
        x_amz_target: XAmzTargetDeleteTlsInspectionConfigurationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteTlsInspectionConfigurationErrorBody]:
        """Deletes the specified TLSInspectionConfiguration.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteTLSInspectionConfiguration"),
            headers=[
                param[XAmzTargetDeleteTlsInspectionConfigurationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_tls_inspection_configuration_error_mapper,
            request_options=request_options,
        )

    def describe_firewall(
        self, x_amz_target: XAmzTargetDescribeFirewallOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribeFirewallErrorBody]:
        """Returns the data objects for the specified firewall.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeFirewall"),
            headers=[
                param[XAmzTargetDescribeFirewallOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_firewall_error_mapper,
            request_options=request_options,
        )

    def describe_firewall_policy(
        self,
        x_amz_target: XAmzTargetDescribeFirewallPolicyOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeFirewallPolicyErrorBody]:
        """Returns the data objects for the specified firewall policy.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeFirewallPolicy"),
            headers=[
                param[XAmzTargetDescribeFirewallPolicyOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_firewall_policy_error_mapper,
            request_options=request_options,
        )

    def describe_logging_configuration(
        self,
        x_amz_target: XAmzTargetDescribeLoggingConfigurationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeLoggingConfigurationErrorBody]:
        """Returns the logging configuration for the specified firewall.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeLoggingConfiguration"),
            headers=[
                param[XAmzTargetDescribeLoggingConfigurationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_logging_configuration_error_mapper,
            request_options=request_options,
        )

    def describe_resource_policy(
        self,
        x_amz_target: XAmzTargetDescribeResourcePolicyOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeResourcePolicyErrorBody]:
        """Retrieves a resource policy that you created in a PutResourcePolicy request.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeResourcePolicy"),
            headers=[
                param[XAmzTargetDescribeResourcePolicyOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_resource_policy_error_mapper,
            request_options=request_options,
        )

    def describe_rule_group(
        self, x_amz_target: XAmzTargetDescribeRuleGroupOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribeRuleGroupErrorBody]:
        """Returns the data objects for the specified rule group.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeRuleGroup"),
            headers=[
                param[XAmzTargetDescribeRuleGroupOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_rule_group_error_mapper,
            request_options=request_options,
        )

    def describe_rule_group_metadata(
        self,
        x_amz_target: XAmzTargetDescribeRuleGroupMetadataOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeRuleGroupMetadataErrorBody]:
        """High-level information about a rule group, returned by operations like create and describe. You can use the
        information provided in the metadata to retrieve and manage a rule group. You can retrieve all objects for a
        rule group by calling DescribeRuleGroup.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeRuleGroupMetadata"),
            headers=[
                param[XAmzTargetDescribeRuleGroupMetadataOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_rule_group_metadata_error_mapper,
            request_options=request_options,
        )

    def describe_tls_inspection_configuration(
        self,
        x_amz_target: XAmzTargetDescribeTlsInspectionConfigurationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeTlsInspectionConfigurationErrorBody]:
        """Returns the data objects for the specified TLS inspection configuration.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeTLSInspectionConfiguration"),
            headers=[
                param[XAmzTargetDescribeTlsInspectionConfigurationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_tls_inspection_configuration_error_mapper,
            request_options=request_options,
        )

    def disassociate_subnets(
        self, x_amz_target: XAmzTargetDisassociateSubnetsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DisassociateSubnetsErrorBody]:
        """Removes the specified subnet associations from the firewall. This removes the firewall endpoints from the
        subnets and removes any network filtering protections that the endpoints were providing.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DisassociateSubnets"),
            headers=[
                param[XAmzTargetDisassociateSubnetsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=disassociate_subnets_error_mapper,
            request_options=request_options,
        )

    def list_firewall_policies(
        self, x_amz_target: XAmzTargetListFirewallPoliciesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListFirewallPoliciesErrorBody]:
        """Retrieves the metadata for the firewall policies that you have defined. Depending on your setting for max
        results and the number of firewall policies, a single call might not return the full list.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListFirewallPolicies"),
            headers=[
                param[XAmzTargetListFirewallPoliciesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_firewall_policies_error_mapper,
            request_options=request_options,
        )

    def list_firewalls(
        self, x_amz_target: XAmzTargetListFirewallsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListFirewallsErrorBody]:
        """Retrieves the metadata for the firewalls that you have defined. If you provide VPC identifiers in your
        request, this returns only the firewalls for those VPCs. Depending on your setting for max results and the
        number of firewalls, a single call might not return the full list.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListFirewalls"),
            headers=[
                param[XAmzTargetListFirewallsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_firewalls_error_mapper,
            request_options=request_options,
        )

    def list_rule_groups(
        self, x_amz_target: XAmzTargetListRuleGroupsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListRuleGroupsErrorBody]:
        """Retrieves the metadata for the rule groups that you have defined. Depending on your setting for max results
        and the number of rule groups, a single call might not return the full list.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListRuleGroups"),
            headers=[
                param[XAmzTargetListRuleGroupsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_rule_groups_error_mapper,
            request_options=request_options,
        )

    def list_tls_inspection_configurations(
        self,
        x_amz_target: XAmzTargetListTlsInspectionConfigurationsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListTlsInspectionConfigurationsErrorBody]:
        """Retrieves the metadata for the TLS inspection configurations that you have defined. Depending on your setting
        for max results and the number of TLS inspection configurations, a single call might not return the full list.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListTLSInspectionConfigurations"),
            headers=[
                param[XAmzTargetListTlsInspectionConfigurationsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_tls_inspection_configurations_error_mapper,
            request_options=request_options,
        )

    def list_tags_for_resource(
        self, x_amz_target: XAmzTargetListTagsForResourceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListTagsForResourceErrorBody]:
        """Retrieves the tags associated with the specified resource. Tags are key:value pairs that you can use to
        categorize and manage your resources, for purposes like billing. For example, you might set the tag key to
        "customer" and the value to the customer name or ID. You can specify one or more tags to add to each Amazon Web
        Services resource, up to 50 tags for a resource. You can tag the Amazon Web Services resources that you manage
        through Network Firewall: firewalls, firewall policies, and rule groups.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListTagsForResource"),
            headers=[
                param[XAmzTargetListTagsForResourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_tags_for_resource_error_mapper,
            request_options=request_options,
        )

    def put_resource_policy(
        self, x_amz_target: XAmzTargetPutResourcePolicyOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, PutResourcePolicyErrorBody]:
        """Creates or updates an IAM policy for your rule group, firewall policy, or firewall. Use this to share these
        resources between accounts. This operation works in conjunction with the Amazon Web Services Resource Access
        Manager (RAM) service to manage resource sharing for Network Firewall. For information about using sharing with
        Network Firewall resources, see Sharing Network Firewall resources in the Network Firewall Developer Guide. Use
        this operation to create or update a resource policy for your Network Firewall rule group, firewall policy, or
        firewall. In the resource policy, you specify the accounts that you want to share the Network Firewall resource
        with and the operations that you want the accounts to be able to perform. When you add an account in the
        resource policy, you then run the following Resource Access Manager (RAM) operations to access and accept the
        shared resource. GetResourceShareInvitations - Returns the Amazon Resource Names (ARNs) of the resource share
        invitations. AcceptResourceShareInvitation - Accepts the share invitation for a specified resource share. For
        additional information about resource sharing using RAM, see Resource Access Manager User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutResourcePolicy"),
            headers=[
                param[XAmzTargetPutResourcePolicyOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=put_resource_policy_error_mapper,
            request_options=request_options,
        )

    def tag_resource(
        self, x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, TagResourceErrorBody]:
        """Adds the specified tags to the specified resource. Tags are key:value pairs that you can use to categorize
        and manage your resources, for purposes like billing. For example, you might set the tag key to "customer" and
        the value to the customer name or ID. You can specify one or more tags to add to each Amazon Web Services
        resource, up to 50 tags for a resource. You can tag the Amazon Web Services resources that you manage through
        Network Firewall: firewalls, firewall policies, and rule groups.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#TagResource"),
            headers=[
                param[XAmzTargetTagResourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=tag_resource_error_mapper,
            request_options=request_options,
        )

    def untag_resource(
        self, x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, UntagResourceErrorBody]:
        """Removes the tags with the specified keys from the specified resource. Tags are key:value pairs that you can
        use to categorize and manage your resources, for purposes like billing. For example, you might set the tag key
        to "customer" and the value to the customer name or ID. You can specify one or more tags to add to each Amazon
        Web Services resource, up to 50 tags for a resource. You can manage tags for the Amazon Web Services resources
        that you manage through Network Firewall: firewalls, firewall policies, and rule groups.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UntagResource"),
            headers=[
                param[XAmzTargetUntagResourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=untag_resource_error_mapper,
            request_options=request_options,
        )

    def update_firewall_delete_protection(
        self,
        x_amz_target: XAmzTargetUpdateFirewallDeleteProtectionOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateFirewallDeleteProtectionErrorBody]:
        """Modifies the flag, DeleteProtection, which indicates whether it is possible to delete the firewall. If the
        flag is set to TRUE, the firewall is protected against deletion. This setting helps protect against accidentally
        deleting a firewall that's in use.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateFirewallDeleteProtection"),
            headers=[
                param[XAmzTargetUpdateFirewallDeleteProtectionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_firewall_delete_protection_error_mapper,
            request_options=request_options,
        )

    def update_firewall_description(
        self,
        x_amz_target: XAmzTargetUpdateFirewallDescriptionOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateFirewallDescriptionErrorBody]:
        """Modifies the description for the specified firewall. Use the description to help you identify the firewall
        when you're working with it.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateFirewallDescription"),
            headers=[
                param[XAmzTargetUpdateFirewallDescriptionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_firewall_description_error_mapper,
            request_options=request_options,
        )

    def update_firewall_encryption_configuration(
        self,
        x_amz_target: XAmzTargetUpdateFirewallEncryptionConfigurationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateFirewallEncryptionConfigurationErrorBody]:
        """A complex type that contains settings for encryption of your firewall resources.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateFirewallEncryptionConfiguration"),
            headers=[
                param[XAmzTargetUpdateFirewallEncryptionConfigurationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_firewall_encryption_configuration_error_mapper,
            request_options=request_options,
        )

    def update_firewall_policy(
        self, x_amz_target: XAmzTargetUpdateFirewallPolicyOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateFirewallPolicyErrorBody]:
        """Updates the properties of the specified firewall policy.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateFirewallPolicy"),
            headers=[
                param[XAmzTargetUpdateFirewallPolicyOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_firewall_policy_error_mapper,
            request_options=request_options,
        )

    def update_firewall_policy_change_protection(
        self,
        x_amz_target: XAmzTargetUpdateFirewallPolicyChangeProtectionOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateFirewallPolicyChangeProtectionErrorBody]:
        """Modifies the flag, ChangeProtection, which indicates whether it is possible to change the firewall. If the
        flag is set to TRUE, the firewall is protected from changes. This setting helps protect against accidentally
        changing a firewall that's in use.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateFirewallPolicyChangeProtection"),
            headers=[
                param[XAmzTargetUpdateFirewallPolicyChangeProtectionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_firewall_policy_change_protection_error_mapper,
            request_options=request_options,
        )

    def update_logging_configuration(
        self,
        x_amz_target: XAmzTargetUpdateLoggingConfigurationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateLoggingConfigurationErrorBody]:
        """Sets the logging configuration for the specified firewall. To change the logging configuration, retrieve the
        LoggingConfiguration by calling DescribeLoggingConfiguration, then change it and provide the modified object to
        this update call. You must change the logging configuration one LogDestinationConfig at a time inside the
        retrieved LoggingConfiguration object. You can perform only one of the following actions in any call to
        UpdateLoggingConfiguration: Create a new log destination object by adding a single LogDestinationConfig array
        element to LogDestinationConfigs. Delete a log destination object by removing a single LogDestinationConfig
        array element from LogDestinationConfigs. Change the LogDestination setting in a single LogDestinationConfig
        array element. You can't change the LogDestinationType or LogType in a LogDestinationConfig. To change these
        settings, delete the existing LogDestinationConfig object and create a new one, using two separate calls to this
        update operation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateLoggingConfiguration"),
            headers=[
                param[XAmzTargetUpdateLoggingConfigurationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_logging_configuration_error_mapper,
            request_options=request_options,
        )

    def update_rule_group(
        self, x_amz_target: XAmzTargetUpdateRuleGroupOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateRuleGroupErrorBody]:
        """Updates the rule settings for the specified rule group. You use a rule group by reference in one or more
        firewall policies. When you modify a rule group, you modify all firewall policies that use the rule group. To
        update a rule group, first call DescribeRuleGroup to retrieve the current RuleGroup object, update the object as
        needed, and then provide the updated object to this call.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateRuleGroup"),
            headers=[
                param[XAmzTargetUpdateRuleGroupOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_rule_group_error_mapper,
            request_options=request_options,
        )

    def update_subnet_change_protection(
        self,
        x_amz_target: XAmzTargetUpdateSubnetChangeProtectionOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateSubnetChangeProtectionErrorBody]:
        """Send a ``POST`` request.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateSubnetChangeProtection"),
            headers=[
                param[XAmzTargetUpdateSubnetChangeProtectionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_subnet_change_protection_error_mapper,
            request_options=request_options,
        )

    def update_tls_inspection_configuration(
        self,
        x_amz_target: XAmzTargetUpdateTlsInspectionConfigurationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateTlsInspectionConfigurationErrorBody]:
        """Updates the TLS inspection configuration settings for the specified TLS inspection configuration. You use a
        TLS inspection configuration by referencing it in one or more firewall policies. When you modify a TLS
        inspection configuration, you modify all firewall policies that use the TLS inspection configuration. To update
        a TLS inspection configuration, first call DescribeTLSInspectionConfiguration to retrieve the current
        TLSInspectionConfiguration object, update the object as needed, and then provide the updated object to this
        call.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateTLSInspectionConfiguration"),
            headers=[
                param[XAmzTargetUpdateTlsInspectionConfigurationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_tls_inspection_configuration_error_mapper,
            request_options=request_options,
        )


class AsyncAwsNetworkFirewallWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def associate_firewall_policy(
        self, x_amz_target: XAmzTargetOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, AssociateFirewallPolicyErrorBody]:
        """Associates a FirewallPolicy to a Firewall. A firewall policy defines how to monitor and manage your VPC
        network traffic, using a collection of inspection rule groups and other settings. Each firewall requires one
        firewall policy association, and you can use the same firewall policy for multiple firewalls.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#AssociateFirewallPolicy"),
            headers=[param[XAmzTargetOrStr]("X-Amz-Target", x_amz_target), param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=associate_firewall_policy_error_mapper,
            request_options=request_options,
        )

    async def associate_subnets(
        self, x_amz_target: XAmzTargetAssociateSubnetsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, AssociateSubnetsErrorBody]:
        """Associates the specified subnets in the Amazon VPC to the firewall. You can specify one subnet for each of
        the Availability Zones that the VPC spans. This request creates an Network Firewall firewall endpoint in each of
        the subnets. To enable the firewall's protections, you must also modify the VPC's route tables for each subnet's
        Availability Zone, to redirect the traffic that's coming into and going out of the zone through the firewall
        endpoint.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#AssociateSubnets"),
            headers=[
                param[XAmzTargetAssociateSubnetsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=associate_subnets_error_mapper,
            request_options=request_options,
        )

    async def create_firewall(
        self, x_amz_target: XAmzTargetCreateFirewallOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, CreateFirewallErrorBody]:
        """Creates an Network Firewall Firewall and accompanying FirewallStatus for a VPC. The firewall defines the
        configuration settings for an Network Firewall firewall. The settings that you can define at creation include
        the firewall policy, the subnets in your VPC to use for the firewall endpoints, and any tags that are attached
        to the firewall Amazon Web Services resource. After you create a firewall, you can provide additional settings,
        like the logging configuration. To update the settings for a firewall, you use the operations that apply to the
        settings themselves, for example UpdateLoggingConfiguration, AssociateSubnets, and
        UpdateFirewallDeleteProtection. To manage a firewall's tags, use the standard Amazon Web Services resource
        tagging operations, ListTagsForResource, TagResource, and UntagResource. To retrieve information about
        firewalls, use ListFirewalls and DescribeFirewall. To generate a report on the last 30 days of traffic monitored
        by a firewall, use StartAnalysisReport.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateFirewall"),
            headers=[
                param[XAmzTargetCreateFirewallOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_firewall_error_mapper,
            request_options=request_options,
        )

    async def create_firewall_policy(
        self,
        x_amz_target: XAmzTargetCreateFirewallPolicyOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateFirewallPolicyErrorBody]:
        """Creates the firewall policy for the firewall according to the specifications. An Network Firewall firewall
        policy defines the behavior of a firewall, in a collection of stateless and stateful rule groups and other
        settings. You can use one firewall policy for multiple firewalls.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateFirewallPolicy"),
            headers=[
                param[XAmzTargetCreateFirewallPolicyOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_firewall_policy_error_mapper,
            request_options=request_options,
        )

    async def create_rule_group(
        self, x_amz_target: XAmzTargetCreateRuleGroupOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, CreateRuleGroupErrorBody]:
        """Creates the specified stateless or stateful rule group, which includes the rules for network traffic
        inspection, a capacity setting, and tags. You provide your rule group specification in your request using either
        RuleGroup or Rules.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateRuleGroup"),
            headers=[
                param[XAmzTargetCreateRuleGroupOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_rule_group_error_mapper,
            request_options=request_options,
        )

    async def create_tls_inspection_configuration(
        self,
        x_amz_target: XAmzTargetCreateTlsInspectionConfigurationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateTlsInspectionConfigurationErrorBody]:
        """Creates an Network Firewall TLS inspection configuration. Network Firewall uses TLS inspection configurations
        to decrypt your firewall's inbound and outbound SSL/TLS traffic. After decryption, Network Firewall inspects the
        traffic according to your firewall policy's stateful rules, and then re-encrypts it before sending it to its
        destination. You can enable inspection of your firewall's inbound traffic, outbound traffic, or both. To use TLS
        inspection with your firewall, you must first import or provision certificates using ACM, create a TLS
        inspection configuration, add that configuration to a new firewall policy, and then associate that policy with
        your firewall. To update the settings for a TLS inspection configuration, use UpdateTLSInspectionConfiguration.
        To manage a TLS inspection configuration's tags, use the standard Amazon Web Services resource tagging
        operations, ListTagsForResource, TagResource, and UntagResource. To retrieve information about TLS inspection
        configurations, use ListTLSInspectionConfigurations and DescribeTLSInspectionConfiguration. For more information
        about TLS inspection configurations, see Inspecting SSL/TLS traffic with TLS inspection configurations

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateTLSInspectionConfiguration"),
            headers=[
                param[XAmzTargetCreateTlsInspectionConfigurationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_tls_inspection_configuration_error_mapper,
            request_options=request_options,
        )

    async def delete_firewall(
        self, x_amz_target: XAmzTargetDeleteFirewallOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteFirewallErrorBody]:
        """Deletes the specified Firewall and its FirewallStatus. This operation requires the firewall's
        DeleteProtection flag to be FALSE. You can't revert this operation. You can check whether a firewall is in use
        by reviewing the route tables for the Availability Zones where you have firewall subnet mappings. Retrieve the
        subnet mappings by calling DescribeFirewall. You define and update the route tables through Amazon VPC. As
        needed, update the route tables for the zones to remove the firewall endpoints. When the route tables no longer
        use the firewall endpoints, you can remove the firewall safely. To delete a firewall, remove the delete
        protection if you need to using UpdateFirewallDeleteProtection, then delete the firewall by calling
        DeleteFirewall.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteFirewall"),
            headers=[
                param[XAmzTargetDeleteFirewallOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_firewall_error_mapper,
            request_options=request_options,
        )

    async def delete_firewall_policy(
        self,
        x_amz_target: XAmzTargetDeleteFirewallPolicyOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteFirewallPolicyErrorBody]:
        """Deletes the specified FirewallPolicy.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteFirewallPolicy"),
            headers=[
                param[XAmzTargetDeleteFirewallPolicyOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_firewall_policy_error_mapper,
            request_options=request_options,
        )

    async def delete_resource_policy(
        self,
        x_amz_target: XAmzTargetDeleteResourcePolicyOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteResourcePolicyErrorBody]:
        """Deletes a resource policy that you created in a PutResourcePolicy request.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteResourcePolicy"),
            headers=[
                param[XAmzTargetDeleteResourcePolicyOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_resource_policy_error_mapper,
            request_options=request_options,
        )

    async def delete_rule_group(
        self, x_amz_target: XAmzTargetDeleteRuleGroupOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteRuleGroupErrorBody]:
        """Deletes the specified RuleGroup.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteRuleGroup"),
            headers=[
                param[XAmzTargetDeleteRuleGroupOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_rule_group_error_mapper,
            request_options=request_options,
        )

    async def delete_tls_inspection_configuration(
        self,
        x_amz_target: XAmzTargetDeleteTlsInspectionConfigurationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteTlsInspectionConfigurationErrorBody]:
        """Deletes the specified TLSInspectionConfiguration.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteTLSInspectionConfiguration"),
            headers=[
                param[XAmzTargetDeleteTlsInspectionConfigurationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_tls_inspection_configuration_error_mapper,
            request_options=request_options,
        )

    async def describe_firewall(
        self, x_amz_target: XAmzTargetDescribeFirewallOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribeFirewallErrorBody]:
        """Returns the data objects for the specified firewall.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeFirewall"),
            headers=[
                param[XAmzTargetDescribeFirewallOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_firewall_error_mapper,
            request_options=request_options,
        )

    async def describe_firewall_policy(
        self,
        x_amz_target: XAmzTargetDescribeFirewallPolicyOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeFirewallPolicyErrorBody]:
        """Returns the data objects for the specified firewall policy.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeFirewallPolicy"),
            headers=[
                param[XAmzTargetDescribeFirewallPolicyOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_firewall_policy_error_mapper,
            request_options=request_options,
        )

    async def describe_logging_configuration(
        self,
        x_amz_target: XAmzTargetDescribeLoggingConfigurationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeLoggingConfigurationErrorBody]:
        """Returns the logging configuration for the specified firewall.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeLoggingConfiguration"),
            headers=[
                param[XAmzTargetDescribeLoggingConfigurationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_logging_configuration_error_mapper,
            request_options=request_options,
        )

    async def describe_resource_policy(
        self,
        x_amz_target: XAmzTargetDescribeResourcePolicyOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeResourcePolicyErrorBody]:
        """Retrieves a resource policy that you created in a PutResourcePolicy request.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeResourcePolicy"),
            headers=[
                param[XAmzTargetDescribeResourcePolicyOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_resource_policy_error_mapper,
            request_options=request_options,
        )

    async def describe_rule_group(
        self,
        x_amz_target: XAmzTargetDescribeRuleGroupOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeRuleGroupErrorBody]:
        """Returns the data objects for the specified rule group.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeRuleGroup"),
            headers=[
                param[XAmzTargetDescribeRuleGroupOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_rule_group_error_mapper,
            request_options=request_options,
        )

    async def describe_rule_group_metadata(
        self,
        x_amz_target: XAmzTargetDescribeRuleGroupMetadataOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeRuleGroupMetadataErrorBody]:
        """High-level information about a rule group, returned by operations like create and describe. You can use the
        information provided in the metadata to retrieve and manage a rule group. You can retrieve all objects for a
        rule group by calling DescribeRuleGroup.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeRuleGroupMetadata"),
            headers=[
                param[XAmzTargetDescribeRuleGroupMetadataOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_rule_group_metadata_error_mapper,
            request_options=request_options,
        )

    async def describe_tls_inspection_configuration(
        self,
        x_amz_target: XAmzTargetDescribeTlsInspectionConfigurationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeTlsInspectionConfigurationErrorBody]:
        """Returns the data objects for the specified TLS inspection configuration.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeTLSInspectionConfiguration"),
            headers=[
                param[XAmzTargetDescribeTlsInspectionConfigurationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_tls_inspection_configuration_error_mapper,
            request_options=request_options,
        )

    async def disassociate_subnets(
        self,
        x_amz_target: XAmzTargetDisassociateSubnetsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DisassociateSubnetsErrorBody]:
        """Removes the specified subnet associations from the firewall. This removes the firewall endpoints from the
        subnets and removes any network filtering protections that the endpoints were providing.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DisassociateSubnets"),
            headers=[
                param[XAmzTargetDisassociateSubnetsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=disassociate_subnets_error_mapper,
            request_options=request_options,
        )

    async def list_firewall_policies(
        self,
        x_amz_target: XAmzTargetListFirewallPoliciesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListFirewallPoliciesErrorBody]:
        """Retrieves the metadata for the firewall policies that you have defined. Depending on your setting for max
        results and the number of firewall policies, a single call might not return the full list.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListFirewallPolicies"),
            headers=[
                param[XAmzTargetListFirewallPoliciesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_firewall_policies_error_mapper,
            request_options=request_options,
        )

    async def list_firewalls(
        self, x_amz_target: XAmzTargetListFirewallsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListFirewallsErrorBody]:
        """Retrieves the metadata for the firewalls that you have defined. If you provide VPC identifiers in your
        request, this returns only the firewalls for those VPCs. Depending on your setting for max results and the
        number of firewalls, a single call might not return the full list.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListFirewalls"),
            headers=[
                param[XAmzTargetListFirewallsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_firewalls_error_mapper,
            request_options=request_options,
        )

    async def list_rule_groups(
        self, x_amz_target: XAmzTargetListRuleGroupsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListRuleGroupsErrorBody]:
        """Retrieves the metadata for the rule groups that you have defined. Depending on your setting for max results
        and the number of rule groups, a single call might not return the full list.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListRuleGroups"),
            headers=[
                param[XAmzTargetListRuleGroupsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_rule_groups_error_mapper,
            request_options=request_options,
        )

    async def list_tls_inspection_configurations(
        self,
        x_amz_target: XAmzTargetListTlsInspectionConfigurationsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListTlsInspectionConfigurationsErrorBody]:
        """Retrieves the metadata for the TLS inspection configurations that you have defined. Depending on your setting
        for max results and the number of TLS inspection configurations, a single call might not return the full list.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListTLSInspectionConfigurations"),
            headers=[
                param[XAmzTargetListTlsInspectionConfigurationsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_tls_inspection_configurations_error_mapper,
            request_options=request_options,
        )

    async def list_tags_for_resource(
        self,
        x_amz_target: XAmzTargetListTagsForResourceOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListTagsForResourceErrorBody]:
        """Retrieves the tags associated with the specified resource. Tags are key:value pairs that you can use to
        categorize and manage your resources, for purposes like billing. For example, you might set the tag key to
        "customer" and the value to the customer name or ID. You can specify one or more tags to add to each Amazon Web
        Services resource, up to 50 tags for a resource. You can tag the Amazon Web Services resources that you manage
        through Network Firewall: firewalls, firewall policies, and rule groups.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListTagsForResource"),
            headers=[
                param[XAmzTargetListTagsForResourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_tags_for_resource_error_mapper,
            request_options=request_options,
        )

    async def put_resource_policy(
        self,
        x_amz_target: XAmzTargetPutResourcePolicyOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, PutResourcePolicyErrorBody]:
        """Creates or updates an IAM policy for your rule group, firewall policy, or firewall. Use this to share these
        resources between accounts. This operation works in conjunction with the Amazon Web Services Resource Access
        Manager (RAM) service to manage resource sharing for Network Firewall. For information about using sharing with
        Network Firewall resources, see Sharing Network Firewall resources in the Network Firewall Developer Guide. Use
        this operation to create or update a resource policy for your Network Firewall rule group, firewall policy, or
        firewall. In the resource policy, you specify the accounts that you want to share the Network Firewall resource
        with and the operations that you want the accounts to be able to perform. When you add an account in the
        resource policy, you then run the following Resource Access Manager (RAM) operations to access and accept the
        shared resource. GetResourceShareInvitations - Returns the Amazon Resource Names (ARNs) of the resource share
        invitations. AcceptResourceShareInvitation - Accepts the share invitation for a specified resource share. For
        additional information about resource sharing using RAM, see Resource Access Manager User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutResourcePolicy"),
            headers=[
                param[XAmzTargetPutResourcePolicyOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=put_resource_policy_error_mapper,
            request_options=request_options,
        )

    async def tag_resource(
        self, x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, TagResourceErrorBody]:
        """Adds the specified tags to the specified resource. Tags are key:value pairs that you can use to categorize
        and manage your resources, for purposes like billing. For example, you might set the tag key to "customer" and
        the value to the customer name or ID. You can specify one or more tags to add to each Amazon Web Services
        resource, up to 50 tags for a resource. You can tag the Amazon Web Services resources that you manage through
        Network Firewall: firewalls, firewall policies, and rule groups.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#TagResource"),
            headers=[
                param[XAmzTargetTagResourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=tag_resource_error_mapper,
            request_options=request_options,
        )

    async def untag_resource(
        self, x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, UntagResourceErrorBody]:
        """Removes the tags with the specified keys from the specified resource. Tags are key:value pairs that you can
        use to categorize and manage your resources, for purposes like billing. For example, you might set the tag key
        to "customer" and the value to the customer name or ID. You can specify one or more tags to add to each Amazon
        Web Services resource, up to 50 tags for a resource. You can manage tags for the Amazon Web Services resources
        that you manage through Network Firewall: firewalls, firewall policies, and rule groups.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UntagResource"),
            headers=[
                param[XAmzTargetUntagResourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=untag_resource_error_mapper,
            request_options=request_options,
        )

    async def update_firewall_delete_protection(
        self,
        x_amz_target: XAmzTargetUpdateFirewallDeleteProtectionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateFirewallDeleteProtectionErrorBody]:
        """Modifies the flag, DeleteProtection, which indicates whether it is possible to delete the firewall. If the
        flag is set to TRUE, the firewall is protected against deletion. This setting helps protect against accidentally
        deleting a firewall that's in use.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateFirewallDeleteProtection"),
            headers=[
                param[XAmzTargetUpdateFirewallDeleteProtectionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_firewall_delete_protection_error_mapper,
            request_options=request_options,
        )

    async def update_firewall_description(
        self,
        x_amz_target: XAmzTargetUpdateFirewallDescriptionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateFirewallDescriptionErrorBody]:
        """Modifies the description for the specified firewall. Use the description to help you identify the firewall
        when you're working with it.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateFirewallDescription"),
            headers=[
                param[XAmzTargetUpdateFirewallDescriptionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_firewall_description_error_mapper,
            request_options=request_options,
        )

    async def update_firewall_encryption_configuration(
        self,
        x_amz_target: XAmzTargetUpdateFirewallEncryptionConfigurationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateFirewallEncryptionConfigurationErrorBody]:
        """A complex type that contains settings for encryption of your firewall resources.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateFirewallEncryptionConfiguration"),
            headers=[
                param[XAmzTargetUpdateFirewallEncryptionConfigurationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_firewall_encryption_configuration_error_mapper,
            request_options=request_options,
        )

    async def update_firewall_policy(
        self,
        x_amz_target: XAmzTargetUpdateFirewallPolicyOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateFirewallPolicyErrorBody]:
        """Updates the properties of the specified firewall policy.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateFirewallPolicy"),
            headers=[
                param[XAmzTargetUpdateFirewallPolicyOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_firewall_policy_error_mapper,
            request_options=request_options,
        )

    async def update_firewall_policy_change_protection(
        self,
        x_amz_target: XAmzTargetUpdateFirewallPolicyChangeProtectionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateFirewallPolicyChangeProtectionErrorBody]:
        """Modifies the flag, ChangeProtection, which indicates whether it is possible to change the firewall. If the
        flag is set to TRUE, the firewall is protected from changes. This setting helps protect against accidentally
        changing a firewall that's in use.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateFirewallPolicyChangeProtection"),
            headers=[
                param[XAmzTargetUpdateFirewallPolicyChangeProtectionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_firewall_policy_change_protection_error_mapper,
            request_options=request_options,
        )

    async def update_logging_configuration(
        self,
        x_amz_target: XAmzTargetUpdateLoggingConfigurationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateLoggingConfigurationErrorBody]:
        """Sets the logging configuration for the specified firewall. To change the logging configuration, retrieve the
        LoggingConfiguration by calling DescribeLoggingConfiguration, then change it and provide the modified object to
        this update call. You must change the logging configuration one LogDestinationConfig at a time inside the
        retrieved LoggingConfiguration object. You can perform only one of the following actions in any call to
        UpdateLoggingConfiguration: Create a new log destination object by adding a single LogDestinationConfig array
        element to LogDestinationConfigs. Delete a log destination object by removing a single LogDestinationConfig
        array element from LogDestinationConfigs. Change the LogDestination setting in a single LogDestinationConfig
        array element. You can't change the LogDestinationType or LogType in a LogDestinationConfig. To change these
        settings, delete the existing LogDestinationConfig object and create a new one, using two separate calls to this
        update operation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateLoggingConfiguration"),
            headers=[
                param[XAmzTargetUpdateLoggingConfigurationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_logging_configuration_error_mapper,
            request_options=request_options,
        )

    async def update_rule_group(
        self, x_amz_target: XAmzTargetUpdateRuleGroupOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateRuleGroupErrorBody]:
        """Updates the rule settings for the specified rule group. You use a rule group by reference in one or more
        firewall policies. When you modify a rule group, you modify all firewall policies that use the rule group. To
        update a rule group, first call DescribeRuleGroup to retrieve the current RuleGroup object, update the object as
        needed, and then provide the updated object to this call.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateRuleGroup"),
            headers=[
                param[XAmzTargetUpdateRuleGroupOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_rule_group_error_mapper,
            request_options=request_options,
        )

    async def update_subnet_change_protection(
        self,
        x_amz_target: XAmzTargetUpdateSubnetChangeProtectionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateSubnetChangeProtectionErrorBody]:
        """Send a ``POST`` request.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateSubnetChangeProtection"),
            headers=[
                param[XAmzTargetUpdateSubnetChangeProtectionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_subnet_change_protection_error_mapper,
            request_options=request_options,
        )

    async def update_tls_inspection_configuration(
        self,
        x_amz_target: XAmzTargetUpdateTlsInspectionConfigurationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateTlsInspectionConfigurationErrorBody]:
        """Updates the TLS inspection configuration settings for the specified TLS inspection configuration. You use a
        TLS inspection configuration by referencing it in one or more firewall policies. When you modify a TLS
        inspection configuration, you modify all firewall policies that use the TLS inspection configuration. To update
        a TLS inspection configuration, first call DescribeTLSInspectionConfiguration to retrieve the current
        TLSInspectionConfiguration object, update the object as needed, and then provide the updated object to this
        call.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateTLSInspectionConfiguration"),
            headers=[
                param[XAmzTargetUpdateTlsInspectionConfigurationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_tls_inspection_configuration_error_mapper,
            request_options=request_options,
        )
