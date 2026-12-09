from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.stream_exception_policy_aws_network_firewall_firewall_policy_v2_api import (
    StreamExceptionPolicyAwsNetworkFirewallFirewallPolicyV2ApiOrStr,
)
from .flow_timeouts import FlowTimeouts, FlowTimeoutsDict


class StatefulEngineOptionsV2(SdkBaseModel):
    stream_exception_policy: Optional[StreamExceptionPolicyAwsNetworkFirewallFirewallPolicyV2ApiOrStr] = Field(
        default=UNSET, alias="StreamExceptionPolicy"
    )
    """How Network Firewall handles traffic on a network connection that breaks midstream. A Next Generation policy
    supports DROP and REJECT. For more information, see Stream exception policy options in your firewall policy in the
    Network Firewall Developer Guide."""

    flow_timeouts: Optional[FlowTimeouts] = Field(default=UNSET, alias="FlowTimeouts")


class StatefulEngineOptionsV2Dict(TypedDict):
    stream_exception_policy: NotRequired[StreamExceptionPolicyAwsNetworkFirewallFirewallPolicyV2ApiOrStr]
    flow_timeouts: NotRequired[FlowTimeoutsDict]
