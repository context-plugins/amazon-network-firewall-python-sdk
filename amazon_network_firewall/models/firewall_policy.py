from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .custom_action import CustomAction, CustomActionDict
from .policy_variables import PolicyVariables, PolicyVariablesDict
from .route53_resolved_ip_validation import Route53ResolvedIpValidation, Route53ResolvedIpValidationDict
from .stateful_engine_options import StatefulEngineOptions, StatefulEngineOptionsDict
from .stateful_rule_group_reference import StatefulRuleGroupReference, StatefulRuleGroupReferenceDict
from .stateless_rule_group_reference import StatelessRuleGroupReference, StatelessRuleGroupReferenceDict


class FirewallPolicy(SdkBaseModel):
    stateless_rule_group_references: Optional[list[StatelessRuleGroupReference]] = Field(
        default=UNSET, alias="StatelessRuleGroupReferences"
    )
    """References to the stateless rule groups that are used in the policy. These define the matching criteria in
    stateless rules."""

    stateless_default_actions: list[str] = Field(alias="StatelessDefaultActions")
    """The actions to take on a packet if it doesn't match any of the stateless rules in the policy. If you want
    non-matching packets to be forwarded for stateful inspection, specify aws:forward_to_sfe. You must specify one of
    the standard actions: aws:pass, aws:drop, or aws:forward_to_sfe. In addition, you can specify custom actions that
    are compatible with your standard section choice. For example, you could specify ["aws:pass"] or you could specify
    ["aws:pass", “customActionName”]. For information about compatibility, see the custom action descriptions under
    CustomAction."""

    stateless_fragment_default_actions: list[str] = Field(alias="StatelessFragmentDefaultActions")
    """The actions to take on a fragmented UDP packet if it doesn't match any of the stateless rules in the policy.
    Network Firewall only manages UDP packet fragments and silently drops packet fragments for other protocols. If you
    want non-matching fragmented UDP packets to be forwarded for stateful inspection, specify aws:forward_to_sfe. You
    must specify one of the standard actions: aws:pass, aws:drop, or aws:forward_to_sfe. In addition, you can specify
    custom actions that are compatible with your standard section choice. For example, you could specify ["aws:pass"] or
    you could specify ["aws:pass","""

    stateless_custom_actions: Optional[list[CustomAction]] = Field(default=UNSET, alias="StatelessCustomActions")
    """The custom action definitions that are available for use in the firewall policy's StatelessDefaultActions
    setting. You name each custom action that you define, and then you can use it by name in your default actions
    specifications."""

    stateful_rule_group_references: Optional[list[StatefulRuleGroupReference]] = Field(
        default=UNSET, alias="StatefulRuleGroupReferences"
    )
    """References to the stateful rule groups that are used in the policy. These define the inspection criteria in
    stateful rules."""

    stateful_default_actions: Optional[list[str]] = Field(default=UNSET, alias="StatefulDefaultActions")
    """The default actions to take on a packet that doesn't match any stateful rules. The stateful default action is
    optional, and is only valid when using the strict rule order. Valid values of the stateful default action:
    aws:drop_strict aws:drop_established aws:alert_strict aws:alert_established aws:drop_established_app_layer
    aws:alert_established_app_layer aws:drop_established_app_layer_to_server aws:alert_established_app_layer_to_server
    For more information, see Strict evaluation order in the Network Firewall Developer Guide."""

    stateful_engine_options: Optional[StatefulEngineOptions] = Field(default=UNSET, alias="StatefulEngineOptions")
    tls_inspection_configuration_arn: Optional[str] = Field(default=UNSET, alias="TLSInspectionConfigurationArn")
    """The Amazon Resource Name (ARN) of the TLS inspection configuration."""

    policy_variables: Optional[PolicyVariables] = Field(default=UNSET, alias="PolicyVariables")
    enable_tls_session_holding: Optional[bool] = Field(default=UNSET, alias="EnableTLSSessionHolding")
    """When true, prevents TCP and TLS packets from reaching destination servers until TLS Inspection has evaluated
    Server Name Indication (SNI) rules. Requires an associated TLS Inspection configuration."""

    route53_resolved_ip_validation: Optional[Route53ResolvedIpValidation] = Field(
        default=UNSET, alias="Route53ResolvedIPValidation"
    )


class FirewallPolicyDict(TypedDict):
    stateless_rule_group_references: NotRequired[list[StatelessRuleGroupReferenceDict]]
    stateless_default_actions: list[str]
    stateless_fragment_default_actions: list[str]
    stateless_custom_actions: NotRequired[list[CustomActionDict]]
    stateful_rule_group_references: NotRequired[list[StatefulRuleGroupReferenceDict]]
    stateful_default_actions: NotRequired[list[str]]
    stateful_engine_options: NotRequired[StatefulEngineOptionsDict]
    tls_inspection_configuration_arn: NotRequired[str]
    policy_variables: NotRequired[PolicyVariablesDict]
    enable_tls_session_holding: NotRequired[bool]
    route53_resolved_ip_validation: NotRequired[Route53ResolvedIpValidationDict]
