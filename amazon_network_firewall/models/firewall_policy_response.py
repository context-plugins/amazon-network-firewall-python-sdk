from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .encryption_configuration import EncryptionConfiguration, EncryptionConfigurationDict
from .enums.firewall_policy_status import FirewallPolicyStatusOrStr
from .firewall_policy_error import FirewallPolicyError, FirewallPolicyErrorDict
from .tag_model import TagModel, TagModelDict


class FirewallPolicyResponse(SdkBaseModel):
    firewall_policy_name: str = Field(alias="FirewallPolicyName")
    """The descriptive name of the firewall policy. You can't change the name of a firewall policy after you create
    it."""

    firewall_policy_arn: str = Field(alias="FirewallPolicyArn")
    """The Amazon Resource Name (ARN) of the firewall policy. If this response is for a create request that had DryRun
    set to TRUE, then this ARN is a placeholder that isn't attached to a valid resource."""

    firewall_policy_id: str = Field(alias="FirewallPolicyId")
    """The unique identifier for the firewall policy."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description of the firewall policy."""

    firewall_policy_status: Optional[FirewallPolicyStatusOrStr] = Field(default=UNSET, alias="FirewallPolicyStatus")
    """The current status of the firewall policy. You can retrieve this for a firewall policy by calling
    DescribeFirewallPolicy and providing the firewall policy's name or ARN."""

    status_message: Optional[str] = Field(default=UNSET, alias="StatusMessage")
    """Additional detail about the firewall policy's current status, when applicable. For example, while an Amazon Route
    53 Resolver DNS Firewall rule group change is in progress, the status is UPDATING and this message is "A DNS
    Firewall rule group change is in progress."
    """

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """The key:value pairs to associate with the resource."""

    consumed_stateless_rule_capacity: Optional[int] = Field(default=UNSET, alias="ConsumedStatelessRuleCapacity")
    """The number of capacity units currently consumed by the policy's stateless rules."""

    consumed_stateful_rule_capacity: Optional[int] = Field(default=UNSET, alias="ConsumedStatefulRuleCapacity")
    """The number of capacity units currently consumed by the policy's stateful rules."""

    consumed_stateful_domain_capacity: Optional[int] = Field(default=UNSET, alias="ConsumedStatefulDomainCapacity")
    """The total number of domain name specifications across all domain list rule groups in the firewall policy that use
    the stateful-domain-rulegroup resource type."""

    number_of_associations: Optional[int] = Field(default=UNSET, alias="NumberOfAssociations")
    """The number of firewalls that are associated with this firewall policy."""

    encryption_configuration: Optional[EncryptionConfiguration] = Field(default=UNSET, alias="EncryptionConfiguration")
    errors: Optional[list[FirewallPolicyError]] = Field(default=UNSET, alias="Errors")
    """Any configuration errors that apply to the firewall policy. Network Firewall detects these errors asynchronously,
    after you create or update the policy, so an error can appear after the request that caused it has already
    succeeded. Each entry describes the problem and how to resolve it, and Network Firewall clears it automatically
    after you resolve the problem."""

    last_modified_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastModifiedTime")
    """The last time that the firewall policy was changed."""


class FirewallPolicyResponseDict(TypedDict):
    firewall_policy_name: str
    firewall_policy_arn: str
    firewall_policy_id: str
    description: NotRequired[str]
    firewall_policy_status: NotRequired[FirewallPolicyStatusOrStr]
    status_message: NotRequired[str]
    tags: NotRequired[list[TagModelDict]]
    consumed_stateless_rule_capacity: NotRequired[int]
    consumed_stateful_rule_capacity: NotRequired[int]
    consumed_stateful_domain_capacity: NotRequired[int]
    number_of_associations: NotRequired[int]
    encryption_configuration: NotRequired[EncryptionConfigurationDict]
    errors: NotRequired[list[FirewallPolicyErrorDict]]
    last_modified_time: NotRequired[RFC3339DateTime]
