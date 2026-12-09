from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class FlowTimeouts(SdkBaseModel):
    tcp_idle_timeout_seconds: Optional[int] = Field(default=UNSET, alias="TcpIdleTimeoutSeconds")
    """The number of seconds that can pass without any TCP traffic sent through the firewall before the firewall
    determines that the connection is idle. After the idle timeout passes, data packets are dropped, however, the next
    TCP SYN packet is considered a new flow and is processed by the firewall. Clients or targets can use TCP keepalive
    packets to reset the idle timeout. You can define the TcpIdleTimeoutSeconds value to be between 60 and 6000 seconds.
    If no value is provided, it defaults to 350 seconds."""


class FlowTimeoutsDict(TypedDict):
    tcp_idle_timeout_seconds: NotRequired[int]
