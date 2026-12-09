from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .availability_zone_mapping import AvailabilityZoneMapping, AvailabilityZoneMappingDict
from .encryption_configuration import EncryptionConfiguration, EncryptionConfigurationDict
from .enums.enabled_analysis_type import EnabledAnalysisTypeOrStr
from .nat_gateway_mapping import NatGatewayMapping, NatGatewayMappingDict
from .proxy_settings import ProxySettings, ProxySettingsDict
from .subnet_mapping import SubnetMapping, SubnetMappingDict
from .tag_model import TagModel, TagModelDict
from .vpc_endpoint import VpcEndpoint, VpcEndpointDict


class CreateFirewallRequest(SdkBaseModel):
    firewall_name: str = Field(alias="FirewallName")
    """The descriptive name of the firewall. You can't change the name of a firewall after you create it."""

    firewall_policy_arn: str = Field(alias="FirewallPolicyArn")
    """The Amazon Resource Name (ARN) of the FirewallPolicy that you want to use for the firewall."""

    vpc_id: Optional[str] = Field(default=UNSET, alias="VpcId")
    """The unique identifier of the VPC where Network Firewall should create the firewall. You can't change this setting
    after you create the firewall."""

    subnet_mappings: Optional[list[SubnetMapping]] = Field(default=UNSET, alias="SubnetMappings")
    """The public subnets to use for your Network Firewall firewalls. Each subnet must belong to a different
    Availability Zone in the VPC. Network Firewall creates a firewall endpoint in each subnet."""

    delete_protection: Optional[bool] = Field(default=UNSET, alias="DeleteProtection")
    """A flag indicating whether it is possible to delete the firewall. A setting of TRUE indicates that the firewall is
    protected against deletion. Use this setting to protect against accidentally deleting a firewall that is in use.
    When you create a firewall, the operation initializes this flag to TRUE."""

    subnet_change_protection: Optional[bool] = Field(default=UNSET, alias="SubnetChangeProtection")
    """A setting indicating whether the firewall is protected against changes to the subnet associations. Use this
    setting to protect against accidentally modifying the subnet associations for a firewall that is in use. When you
    create a firewall, the operation initializes this setting to TRUE."""

    firewall_policy_change_protection: Optional[bool] = Field(default=UNSET, alias="FirewallPolicyChangeProtection")
    """A setting indicating whether the firewall is protected against a change to the firewall policy association. Use
    this setting to protect against accidentally modifying the firewall policy for a firewall that is in use. When you
    create a firewall, the operation initializes this setting to TRUE."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description of the firewall."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """The key:value pairs to associate with the resource."""

    encryption_configuration: Optional[EncryptionConfiguration] = Field(default=UNSET, alias="EncryptionConfiguration")
    enabled_analysis_types: Optional[list[EnabledAnalysisTypeOrStr]] = Field(
        default=UNSET, alias="EnabledAnalysisTypes"
    )
    """An optional setting indicating the specific traffic analysis types to enable on the firewall."""

    transit_gateway_id: Optional[str] = Field(default=UNSET, alias="TransitGatewayId")
    """Required when creating a transit gateway-attached firewall. The unique identifier of the transit gateway to
    attach to this firewall. You can provide either a transit gateway from your account or one that has been shared with
    you through Resource Access Manager. After creating the firewall, you cannot change the transit gateway association.
    To use a different transit gateway, you must create a new firewall. For information about creating firewalls, see
    CreateFirewall. For specific guidance about transit gateway-attached firewalls, see Considerations for transit
    gateway-attached firewalls in the"""

    availability_zone_mappings: Optional[list[AvailabilityZoneMapping]] = Field(
        default=UNSET, alias="AvailabilityZoneMappings"
    )
    """Required. The Availability Zones where you want to create firewall endpoints for a transit gateway-attached
    firewall. You must specify at least one Availability Zone. Consider enabling the firewall in every Availability Zone
    where you have workloads to maintain Availability Zone isolation. You can modify Availability Zones later using
    AssociateAvailabilityZones or DisassociateAvailabilityZones, but this may briefly disrupt traffic. The
    AvailabilityZoneChangeProtection setting controls whether you can make these modifications."""

    availability_zone_change_protection: Optional[bool] = Field(default=UNSET, alias="AvailabilityZoneChangeProtection")
    """Optional. A setting indicating whether the firewall is protected against changes to its Availability Zone
    configuration. When set to TRUE, you cannot add or remove Availability Zones without first disabling this protection
    using UpdateAvailabilityZoneChangeProtection. Default value: FALSE"""

    nat_gateway_mappings: Optional[list[NatGatewayMapping]] = Field(default=UNSET, alias="NatGatewayMappings")
    """The NAT gateways that the firewall uses to proxy traffic when NoSourcePreservation is TRUE. Network Firewall
    attaches the firewall to each NAT gateway that you specify, so that egress traffic is proxied through the NAT
    gateway."""

    proxy_settings: Optional[ProxySettings] = Field(default=UNSET, alias="ProxySettings")
    no_source_preservation: Optional[bool] = Field(default=UNSET, alias="NoSourcePreservation")
    """Optional. Indicates whether the firewall operates in proxy mode, in which the source IP address of the traffic is
    not preserved. When set to TRUE, the firewall proxies traffic through a NAT gateway and the traffic reaching the
    destination uses the NAT gateway's IP address as the source. When you set this to TRUE, you must specify
    NatGatewayMappings and VpcEndpoint instead of a top-level VpcId and SubnetMappings. You can't change this setting
    after you create the firewall. Default value: FALSE"""

    vpc_endpoint: Optional[VpcEndpoint] = Field(default=UNSET, alias="VpcEndpoint")


class CreateFirewallRequestDict(TypedDict):
    firewall_name: str
    firewall_policy_arn: str
    vpc_id: NotRequired[str]
    subnet_mappings: NotRequired[list[SubnetMappingDict]]
    delete_protection: NotRequired[bool]
    subnet_change_protection: NotRequired[bool]
    firewall_policy_change_protection: NotRequired[bool]
    description: NotRequired[str]
    tags: NotRequired[list[TagModelDict]]
    encryption_configuration: NotRequired[EncryptionConfigurationDict]
    enabled_analysis_types: NotRequired[list[EnabledAnalysisTypeOrStr]]
    transit_gateway_id: NotRequired[str]
    availability_zone_mappings: NotRequired[list[AvailabilityZoneMappingDict]]
    availability_zone_change_protection: NotRequired[bool]
    nat_gateway_mappings: NotRequired[list[NatGatewayMappingDict]]
    proxy_settings: NotRequired[ProxySettingsDict]
    no_source_preservation: NotRequired[bool]
    vpc_endpoint: NotRequired[VpcEndpointDict]
