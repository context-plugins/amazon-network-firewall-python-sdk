from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ProtocolFirewallRule(str, Enum):
    """The protocol of the rule's hook. The protocol is derived from the hook and must match the hook's protocol prefix.
    Network Firewall rejects a rule whose protocol doesn't match its hook."""

    IP = "IP"
    TCP = "TCP"
    UDP = "UDP"
    ICMP = "ICMP"
    HTTP = "HTTP"
    FTP = "FTP"
    TLS = "TLS"
    SMB = "SMB"
    DNS = "DNS"
    DCERPC = "DCERPC"
    SSH = "SSH"
    SMTP = "SMTP"
    MSN = "MSN"
    KRB5 = "KRB5"
    IKEV2 = "IKEV2"
    TFTP = "TFTP"
    NTP = "NTP"
    DHCP = "DHCP"
    HTTP2 = "HTTP2"
    QUIC = "QUIC"
    ICMPV4 = "ICMPV4"
    ICMPV6 = "ICMPV6"
    SCTP = "SCTP"
    IPV4 = "IPV4"
    IPV6 = "IPV6"
    DOH2 = "DOH2"
    FTP_DATA = "FTP_DATA"
    NFS = "NFS"
    RDP = "RDP"
    RFB = "RFB"
    MQTT = "MQTT"
    PGSQL = "PGSQL"
    SNMP = "SNMP"
    TELNET = "TELNET"
    WEBSOCKET = "WEBSOCKET"
    LDAP = "LDAP"
    POP3 = "POP3"
    MDNS = "MDNS"
    BITTORRENT_DHT = "BITTORRENT_DHT"
    DNP3 = "DNP3"

    __str__ = str.__str__


ProtocolFirewallRuleOrStr: TypeAlias = Annotated[ProtocolFirewallRule | str, open_enum_validator(ProtocolFirewallRule)]
