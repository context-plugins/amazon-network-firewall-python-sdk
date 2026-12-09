from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StreamExceptionPolicyAwsNetworkFirewallFirewallPolicyV2Api(str, Enum):
    """How Network Firewall handles traffic on a network connection that breaks midstream. A Next Generation policy
    supports DROP and REJECT. For more information, see Stream exception policy options in your firewall policy in the
    Network Firewall Developer Guide."""

    DROP = "DROP"
    REJECT = "REJECT"

    __str__ = str.__str__


StreamExceptionPolicyAwsNetworkFirewallFirewallPolicyV2ApiOrStr: TypeAlias = Annotated[
    StreamExceptionPolicyAwsNetworkFirewallFirewallPolicyV2Api | str,
    open_enum_validator(StreamExceptionPolicyAwsNetworkFirewallFirewallPolicyV2Api),
]
