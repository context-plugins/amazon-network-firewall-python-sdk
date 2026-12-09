from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .analysis_result import AnalysisResult, AnalysisResultDict
from .encryption_configuration import EncryptionConfiguration, EncryptionConfigurationDict
from .enums.rule_group_status import RuleGroupStatusOrStr
from .enums.type_stateless import TypeStatelessOrStr
from .source_metadata import SourceMetadata, SourceMetadataDict
from .summary_configuration import SummaryConfiguration, SummaryConfigurationDict
from .tag_model import TagModel, TagModelDict


class RuleGroupResponse(SdkBaseModel):
    rule_group_arn: str = Field(alias="RuleGroupArn")
    """The Amazon Resource Name (ARN) of the rule group. If this response is for a create request that had DryRun set to
    TRUE, then this ARN is a placeholder that isn't attached to a valid resource."""

    rule_group_name: str = Field(alias="RuleGroupName")
    """The descriptive name of the rule group. You can't change the name of a rule group after you create it."""

    rule_group_id: str = Field(alias="RuleGroupId")
    """The unique identifier for the rule group."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description of the rule group."""

    type_: Optional[TypeStatelessOrStr] = Field(default=UNSET, alias="Type")
    """Indicates the type of the rule group. Valid values are: STATELESS - Stateless rules, for use in a Classic Network
    Firewall policy. STATEFUL - Stateful rules, for use in a Classic Network Firewall policy. FIREWALL - Firewall engine
    rules, for use in a Next Generation policy. IPS - IPS engine rules, for use in a Next Generation policy."""

    capacity: Optional[int] = Field(default=UNSET, alias="Capacity")
    """The maximum operating resources that this rule group can use. Rule group capacity is fixed at creation. When you
    update a rule group, you are limited to this capacity. When you reference a rule group from a firewall policy,
    Network Firewall reserves this capacity for the rule group. You can retrieve the capacity that would be required for
    a rule group before you create the rule group by calling CreateRuleGroup with DryRun set to TRUE."""

    rule_group_status: Optional[RuleGroupStatusOrStr] = Field(default=UNSET, alias="RuleGroupStatus")
    """Detailed information about the current status of a rule group."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """The key:value pairs to associate with the resource."""

    consumed_capacity: Optional[int] = Field(default=UNSET, alias="ConsumedCapacity")
    """The number of capacity units currently consumed by the rule group rules."""

    number_of_associations: Optional[int] = Field(default=UNSET, alias="NumberOfAssociations")
    """The number of firewall policies that use this rule group."""

    encryption_configuration: Optional[EncryptionConfiguration] = Field(default=UNSET, alias="EncryptionConfiguration")
    source_metadata: Optional[SourceMetadata] = Field(default=UNSET, alias="SourceMetadata")
    sns_topic: Optional[str] = Field(default=UNSET, alias="SnsTopic")
    """The Amazon Resource Name (ARN) of the Amazon Simple Notification Service SNS topic that's used to record changes
    to the managed rule group. You can subscribe to the SNS topic to receive notifications when the managed rule group
    is modified, such as for new versions and for version expiration. For more information, see the Amazon Simple
    Notification Service Developer Guide.."""

    last_modified_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastModifiedTime")
    """The last time that the rule group was changed."""

    analysis_results: Optional[list[AnalysisResult]] = Field(default=UNSET, alias="AnalysisResults")
    """The list of analysis results for AnalyzeRuleGroup. If you set AnalyzeRuleGroup to TRUE in CreateRuleGroup,
    UpdateRuleGroup, or DescribeRuleGroup, Network Firewall analyzes the rule group and identifies the rules that might
    adversely effect your firewall's functionality. For example, if Network Firewall detects a rule that's routing
    traffic asymmetrically, which impacts the service's ability to properly process traffic, the service includes the
    rule in the list of analysis results."""

    summary_configuration: Optional[SummaryConfiguration] = Field(default=UNSET, alias="SummaryConfiguration")


class RuleGroupResponseDict(TypedDict):
    rule_group_arn: str
    rule_group_name: str
    rule_group_id: str
    description: NotRequired[str]
    type_: NotRequired[TypeStatelessOrStr]
    capacity: NotRequired[int]
    rule_group_status: NotRequired[RuleGroupStatusOrStr]
    tags: NotRequired[list[TagModelDict]]
    consumed_capacity: NotRequired[int]
    number_of_associations: NotRequired[int]
    encryption_configuration: NotRequired[EncryptionConfigurationDict]
    source_metadata: NotRequired[SourceMetadataDict]
    sns_topic: NotRequired[str]
    last_modified_time: NotRequired[RFC3339DateTime]
    analysis_results: NotRequired[list[AnalysisResultDict]]
    summary_configuration: NotRequired[SummaryConfigurationDict]
