from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateFirewallAnalysisSettings(str, Enum):
    NETWORK_FIREWALL_20201112_UPDATE_FIREWALL_ANALYSIS_SETTINGS = "NetworkFirewall_20201112.UpdateFirewallAnalysisSettings"

    __str__ = str.__str__


XAmzTargetUpdateFirewallAnalysisSettingsOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateFirewallAnalysisSettings | str, open_enum_validator(XAmzTargetUpdateFirewallAnalysisSettings)
]
