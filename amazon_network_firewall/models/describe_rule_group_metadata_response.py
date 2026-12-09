from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.type_stateful import TypeStatefulOrStr
from .stateful_rule_options import StatefulRuleOptions, StatefulRuleOptionsDict


class DescribeRuleGroupMetadataResponse(SdkBaseModel):
    rule_group_arn: str = Field(alias="RuleGroupArn")
    """The descriptive name of the rule group. You can't change the name of a rule group after you create it. You must
    specify the ARN or the name, and you can specify both."""

    rule_group_name: str = Field(alias="RuleGroupName")
    """The descriptive name of the rule group. You can't change the name of a rule group after you create it. You must
    specify the ARN or the name, and you can specify both."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """Returns the metadata objects for the specified rule group."""

    type_: Optional[TypeStatefulOrStr] = Field(default=UNSET, alias="Type")
    """Indicates the type of the rule group. Valid values are: STATELESS - Stateless rules, for use in a Classic Network
    Firewall policy. STATEFUL - Stateful rules, for use in a Classic Network Firewall policy. FIREWALL - Firewall engine
    rules, for use in a Next Generation policy. IPS - IPS engine rules, for use in a Next Generation policy. This
    setting is required for requests that do not include the RuleGroupARN."""

    capacity: Optional[int] = Field(default=UNSET, alias="Capacity")
    """The maximum operating resources that this rule group can use. Rule group capacity is fixed at creation. When you
    update a rule group, you are limited to this capacity. When you reference a rule group from a firewall policy,
    Network Firewall reserves this capacity for the rule group. You can retrieve the capacity that would be required for
    a rule group before you create the rule group by calling CreateRuleGroup with DryRun set to TRUE."""

    stateful_rule_options: Optional[StatefulRuleOptions] = Field(default=UNSET, alias="StatefulRuleOptions")
    last_modified_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastModifiedTime")
    """A timestamp indicating when the rule group was last modified."""

    vendor_name: Optional[str] = Field(default=UNSET, alias="VendorName")
    """The name of the Amazon Web Services Marketplace vendor that provides this rule group."""

    product_id: Optional[str] = Field(default=UNSET, alias="ProductId")
    """The unique identifier for the product listing associated with this rule group."""

    listing_name: Optional[str] = Field(default=UNSET, alias="ListingName")
    """The display name of the product listing for this rule group."""


class DescribeRuleGroupMetadataResponseDict(TypedDict):
    rule_group_arn: str
    rule_group_name: str
    description: NotRequired[str]
    type_: NotRequired[TypeStatefulOrStr]
    capacity: NotRequired[int]
    stateful_rule_options: NotRequired[StatefulRuleOptionsDict]
    last_modified_time: NotRequired[RFC3339DateTime]
    vendor_name: NotRequired[str]
    product_id: NotRequired[str]
    listing_name: NotRequired[str]
