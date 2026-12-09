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


class Firewall(SdkBaseModel):
    firewall_name: Optional[str] = Field(default=UNSET, alias="FirewallName")
    """The descriptive name of the firewall. You can't change the name of a firewall after you create it."""

    firewall_arn: Optional[str] = Field(default=UNSET, alias="FirewallArn")
    """The Amazon Resource Name (ARN) of the firewall."""

    firewall_policy_arn: str = Field(alias="FirewallPolicyArn")
    """The Amazon Resource Name (ARN) of the firewall policy. The relationship of firewall to firewall policy is many to
    one. Each firewall requires one firewall policy association, and you can use the same firewall policy for multiple
    firewalls."""

    vpc_id: str = Field(alias="VpcId")
    """The unique identifier of the VPC where the firewall is in use."""

    subnet_mappings: list[SubnetMapping] = Field(alias="SubnetMappings")
    """The primary public subnets that Network Firewall is using for the firewall. Network Firewall creates a firewall
    endpoint in each subnet. Create a subnet mapping for each Availability Zone where you want to use the firewall.
    These subnets are all defined for a single, primary VPC, and each must belong to a different Availability Zone. Each
    of these subnets establishes the availability of the firewall in its Availability Zone. In addition to these
    subnets, you can define other endpoints for the firewall in VpcEndpointAssociation resources. You can define these
    additional endpoints for any VPC, a"""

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

    firewall_id: str = Field(alias="FirewallId")
    """The unique identifier for the firewall."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    encryption_configuration: Optional[EncryptionConfiguration] = Field(default=UNSET, alias="EncryptionConfiguration")
    number_of_associations: Optional[int] = Field(default=UNSET, alias="NumberOfAssociations")
    """The number of VpcEndpointAssociation resources that use this firewall."""

    enabled_analysis_types: Optional[list[EnabledAnalysisTypeOrStr]] = Field(
        default=UNSET, alias="EnabledAnalysisTypes"
    )
    """An optional setting indicating the specific traffic analysis types to enable on the firewall."""

    transit_gateway_id: Optional[str] = Field(default=UNSET, alias="TransitGatewayId")
    """The unique identifier of the transit gateway associated with this firewall. This field is only present for
    transit gateway-attached firewalls."""

    transit_gateway_owner_account_id: Optional[str] = Field(default=UNSET, alias="TransitGatewayOwnerAccountId")
    """The Amazon Web Services account ID that owns the transit gateway. This may be different from the firewall owner's
    account ID when using a shared transit gateway."""

    availability_zone_mappings: Optional[list[AvailabilityZoneMapping]] = Field(
        default=UNSET, alias="AvailabilityZoneMappings"
    )
    """The Availability Zones where the firewall endpoints are created for a transit gateway-attached firewall. Each
    mapping specifies an Availability Zone where the firewall processes traffic."""

    availability_zone_change_protection: Optional[bool] = Field(default=UNSET, alias="AvailabilityZoneChangeProtection")
    """A setting indicating whether the firewall is protected against changes to its Availability Zone configuration.
    When set to TRUE, you must first disable this protection before adding or removing Availability Zones."""

    nat_gateway_mappings: Optional[list[NatGatewayMapping]] = Field(default=UNSET, alias="NatGatewayMappings")
    """The NAT gateways that the firewall uses to proxy traffic. This is set for proxy mode firewalls, where
    NoSourcePreservation is TRUE."""

    proxy_settings: Optional[ProxySettings] = Field(default=UNSET, alias="ProxySettings")
    no_source_preservation: Optional[bool] = Field(default=UNSET, alias="NoSourcePreservation")
    """Indicates whether the firewall operates in proxy mode, in which the source IP address of the traffic is not
    preserved. When this value is TRUE, the firewall proxies traffic through a NAT gateway and uses the NAT gateway's IP
    address as the source for traffic reaching the destination."""

    vpc_endpoint: Optional[VpcEndpoint] = Field(default=UNSET, alias="VpcEndpoint")


class FirewallDict(TypedDict):
    firewall_name: NotRequired[str]
    firewall_arn: NotRequired[str]
    firewall_policy_arn: str
    vpc_id: str
    subnet_mappings: list[SubnetMappingDict]
    delete_protection: NotRequired[bool]
    subnet_change_protection: NotRequired[bool]
    firewall_policy_change_protection: NotRequired[bool]
    description: NotRequired[str]
    firewall_id: str
    tags: NotRequired[list[TagModelDict]]
    encryption_configuration: NotRequired[EncryptionConfigurationDict]
    number_of_associations: NotRequired[int]
    enabled_analysis_types: NotRequired[list[EnabledAnalysisTypeOrStr]]
    transit_gateway_id: NotRequired[str]
    transit_gateway_owner_account_id: NotRequired[str]
    availability_zone_mappings: NotRequired[list[AvailabilityZoneMappingDict]]
    availability_zone_change_protection: NotRequired[bool]
    nat_gateway_mappings: NotRequired[list[NatGatewayMappingDict]]
    proxy_settings: NotRequired[ProxySettingsDict]
    no_source_preservation: NotRequired[bool]
    vpc_endpoint: NotRequired[VpcEndpointDict]
