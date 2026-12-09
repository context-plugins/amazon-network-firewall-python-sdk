from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .encryption_configuration import EncryptionConfiguration, EncryptionConfigurationDict
from .firewall_policy import FirewallPolicy, FirewallPolicyDict


class UpdateFirewallPolicyRequest(SdkBaseModel):
    update_token: str = Field(alias="UpdateToken")
    """A token used for optimistic locking. Network Firewall returns a token to your requests that access the firewall
    policy. The token marks the state of the policy resource at the time of the request. To make changes to the policy,
    you provide the token in your request. Network Firewall uses the token to ensure that the policy hasn't changed
    since you last retrieved it. If it has changed, the operation fails with an InvalidTokenException. If this happens,
    retrieve the firewall policy again to get a current copy of it with current token. Reapply your changes as needed,
    then try the operation again"""

    firewall_policy_arn: Optional[str] = Field(default=UNSET, alias="FirewallPolicyArn")
    """The Amazon Resource Name (ARN) of the firewall policy. You must specify the ARN or the name, and you can specify
    both."""

    firewall_policy_name: Optional[str] = Field(default=UNSET, alias="FirewallPolicyName")
    """The descriptive name of the firewall policy. You can't change the name of a firewall policy after you create it.
    You must specify the ARN or the name, and you can specify both."""

    firewall_policy: FirewallPolicy = Field(alias="FirewallPolicy")
    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description of the firewall policy."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Indicates whether you want Network Firewall to just check the validity of the request, rather than run the
    request. If set to TRUE, Network Firewall checks whether the request can run successfully, but doesn't actually make
    the requested changes. The call returns the value that the request would return if you ran it with dry run set to
    FALSE, but doesn't make additions or changes to your resources. This option allows you to make sure that you have
    the required permissions to run the request and that your request parameters are valid. If set to FALSE, Network
    Firewall makes the requested change"""

    encryption_configuration: Optional[EncryptionConfiguration] = Field(default=UNSET, alias="EncryptionConfiguration")


class UpdateFirewallPolicyRequestDict(TypedDict):
    update_token: str
    firewall_policy_arn: NotRequired[str]
    firewall_policy_name: NotRequired[str]
    firewall_policy: FirewallPolicyDict
    description: NotRequired[str]
    dry_run: NotRequired[bool]
    encryption_configuration: NotRequired[EncryptionConfigurationDict]
