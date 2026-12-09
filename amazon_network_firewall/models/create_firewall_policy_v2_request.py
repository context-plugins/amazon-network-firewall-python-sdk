from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .encryption_configuration import EncryptionConfiguration, EncryptionConfigurationDict
from .firewall_policy_v2 import FirewallPolicyV2, FirewallPolicyV2Dict
from .tag_model import TagModel, TagModelDict


class CreateFirewallPolicyV2Request(SdkBaseModel):
    firewall_policy_v2_name: str = Field(alias="FirewallPolicyV2Name")
    """The descriptive name of the Next Generation policy. You can't change the name of a firewall policy after you
    create it."""

    firewall_policy_v2: FirewallPolicyV2 = Field(alias="FirewallPolicyV2")
    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description of the firewall policy."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """The key:value pairs to associate with the resource."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Indicates whether you want Network Firewall to just check the validity of the request, rather than run the
    request. If set to TRUE, Network Firewall checks whether the request can run successfully, but doesn't actually make
    the requested changes. The call returns the value that the request would return if you ran it with dry run set to
    FALSE, but doesn't make additions or changes to your resources. This option allows you to make sure that you have
    the required permissions to run the request and that your request parameters are valid. If set to FALSE, Network
    Firewall makes the requested change"""

    encryption_configuration: Optional[EncryptionConfiguration] = Field(default=UNSET, alias="EncryptionConfiguration")


class CreateFirewallPolicyV2RequestDict(TypedDict):
    firewall_policy_v2_name: str
    firewall_policy_v2: FirewallPolicyV2Dict
    description: NotRequired[str]
    tags: NotRequired[list[TagModelDict]]
    dry_run: NotRequired[bool]
    encryption_configuration: NotRequired[EncryptionConfigurationDict]
