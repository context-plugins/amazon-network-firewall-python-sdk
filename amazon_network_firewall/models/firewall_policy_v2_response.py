from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .encryption_configuration import EncryptionConfiguration, EncryptionConfigurationDict
from .enums.firewall_policy_v2_status import FirewallPolicyV2StatusOrStr
from .firewall_policy_error import FirewallPolicyError, FirewallPolicyErrorDict
from .tag_model import TagModel, TagModelDict


class FirewallPolicyV2Response(SdkBaseModel):
    firewall_policy_v2_name: str = Field(alias="FirewallPolicyV2Name")
    """The descriptive name of the Next Generation policy. You can't change the name of a firewall policy after you
    create it."""

    firewall_policy_v2_arn: str = Field(alias="FirewallPolicyV2Arn")
    """The Amazon Resource Name (ARN) of the Next Generation policy."""

    firewall_policy_v2_id: str = Field(alias="FirewallPolicyV2Id")
    """The unique identifier of the Next Generation policy. Network Firewall assigns this identifier when you create the
    policy."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description of the Next Generation policy."""

    firewall_policy_v2_status: Optional[FirewallPolicyV2StatusOrStr] = Field(
        default=UNSET, alias="FirewallPolicyV2Status"
    )
    """The current status of the Next Generation policy. A policy must be in the ACTIVE state before you can use it in a
    firewall."""

    status_message: Optional[str] = Field(default=UNSET, alias="StatusMessage")
    """Additional information about the current status of the Next Generation policy."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """The key-value tag pairs that are associated with the Next Generation policy."""

    consumed_firewall_rule_capacity: Optional[int] = Field(default=UNSET, alias="ConsumedFirewallRuleCapacity")
    """The number of firewall engine rule capacity units that the policy's firewall section currently consumes."""

    consumed_ips_rule_capacity: Optional[int] = Field(default=UNSET, alias="ConsumedIpsRuleCapacity")
    """The number of IPS engine rule capacity units that the policy's IPS section currently consumes."""

    consumed_ips_domain_capacity: Optional[int] = Field(default=UNSET, alias="ConsumedIpsDomainCapacity")
    """The number of IPS domain list capacity units that the policy's IPS section currently consumes."""

    number_of_associations: Optional[int] = Field(default=UNSET, alias="NumberOfAssociations")
    """The number of firewalls that are associated with the Next Generation policy."""

    encryption_configuration: Optional[EncryptionConfiguration] = Field(default=UNSET, alias="EncryptionConfiguration")
    errors: Optional[list[FirewallPolicyError]] = Field(default=UNSET, alias="Errors")
    """Any configuration errors that apply to the Next Generation policy. Network Firewall detects these errors
    asynchronously, after you create or update the policy, so an error can appear after the request that caused it has
    already succeeded. Each entry describes the problem and how to resolve it, and Network Firewall clears it
    automatically after you resolve the problem."""

    last_modified_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastModifiedTime")
    """The last time that the Next Generation policy was changed."""


class FirewallPolicyV2ResponseDict(TypedDict):
    firewall_policy_v2_name: str
    firewall_policy_v2_arn: str
    firewall_policy_v2_id: str
    description: NotRequired[str]
    firewall_policy_v2_status: NotRequired[FirewallPolicyV2StatusOrStr]
    status_message: NotRequired[str]
    tags: NotRequired[list[TagModelDict]]
    consumed_firewall_rule_capacity: NotRequired[int]
    consumed_ips_rule_capacity: NotRequired[int]
    consumed_ips_domain_capacity: NotRequired[int]
    number_of_associations: NotRequired[int]
    encryption_configuration: NotRequired[EncryptionConfigurationDict]
    errors: NotRequired[list[FirewallPolicyErrorDict]]
    last_modified_time: NotRequired[RFC3339DateTime]
