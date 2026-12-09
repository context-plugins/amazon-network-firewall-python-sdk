from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.generated_rules_type import GeneratedRulesTypeOrStr
from .enums.target_type import TargetTypeOrStr


class RulesSourceList(SdkBaseModel):
    targets: list[str] = Field(alias="Targets")
    """The domains that you want to inspect for in your traffic flows. Valid domain specifications are the following:
    Explicit names. For example, abc.example.com matches only the domain abc.example.com. Names that use a domain
    wildcard, which you indicate with an initial '.'. For example,.example.com matches example.com and matches all
    subdomains of example.com, such as abc.example.com and www.example.com."""

    target_types: list[TargetTypeOrStr] = Field(alias="TargetTypes")
    """The types of matching to perform against the domains in Targets. You can specify any combination of the
    following: AWS_ROUTE_53_RESOLVED_DOMAIN – Match the domain against the domain that the Amazon Route 53 Resolver
    resolved the connection's destination IP address for. HTTP_HOST – Match the domain against the Host header of HTTP
    traffic. TLS_SNI – Match the domain against the Server Name Indication (SNI) of HTTPS traffic.
    AWS_ROUTE_53_RESOLVED_DOMAIN matches on how the destination IP address was resolved, rather than on the domain that
    the client asserts in its TLS SNI or HTTP Host header. Thi"""

    generated_rules_type: GeneratedRulesTypeOrStr = Field(alias="GeneratedRulesType")
    """Whether you want to apply allow, reject, alert, or drop behavior to the domains in your target list. When logging
    is enabled and you choose Alert, traffic that matches the domain specifications generates an alert in the firewall's
    logs. Then, traffic either passes, is rejected, or drops based on other rules in the firewall policy."""


class RulesSourceListDict(TypedDict):
    targets: list[str]
    target_types: list[TargetTypeOrStr]
    generated_rules_type: GeneratedRulesTypeOrStr
