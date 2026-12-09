from __future__ import annotations

import os
from collections.abc import Callable, Sequence
from functools import cached_property
from types import TracebackType

from typing_extensions import Self

from .apis.aws_network_firewall import AwsNetworkFirewall
from .apis.container_association import ContainerAssociation
from .apis.firewall_policy_v2_api import FirewallPolicyV2Api
from .apis.network_firewall_transit_gateway_attachment import NetworkFirewallTransitGatewayAttachment
from .apis.operations import Operations
from .apis.proxy_api import ProxyApi
from .apis.proxy_configuration_api import ProxyConfigurationApi
from .apis.proxy_rule_api import ProxyRuleApi
from .apis.proxy_rule_group_api import ProxyRuleGroupApi
from .apis.vpc_endpoint_association_api import VpcEndpointAssociationApi
from .auth import AuthSchemes
from .base_client import DEFAULT_TIMEOUT, BaseAmazonNetworkFirewallClient
from .core import (
    OPERATING_SYSTEM,
    PYTHON_RUNTIME,
    ApiKeyHeaderScheme,
    HttpClient,
    Httpx2Client,
    LoggingOptionsOrDict,
    RawClient,
    RetryOptionsOrDict,
    SdkHook,
    SdkHooksDict,
    UnconfiguredAuthScheme,
    param,
)


class AmazonNetworkFirewallClient(BaseAmazonNetworkFirewallClient[RawClient]):
    def __init__(
        self,
        *,
        base_url: str | None = None,
        timeout: float = DEFAULT_TIMEOUT,
        retry_options: int | RetryOptionsOrDict | None = None,
        logging_options: LoggingOptionsOrDict | None = None,
        hooks: Sequence[SdkHook] | SdkHooksDict | None = None,
        custom_http_client: HttpClient | None = None,
        sigv4: str | Callable[[], str] | None = None,
    ) -> None:
        super().__init__(
            base_url=base_url, timeout=timeout, retry_options=retry_options, logging_options=logging_options
        )
        self._raw_client = RawClient(
            http_client=custom_http_client if custom_http_client is not None else Httpx2Client(timeout=timeout),
            retry_options=self._retry_options,
            logging_options=self._logging_options,
            hooks=hooks if hooks is not None else [],
            global_headers=[
                param[str]("User-Agent", "AmazonNetworkFirewallClient/0.1.0 Python"),
                param[str]("X-APIMatic-Lang", "Python"),
                param[str]("X-APIMatic-Package-Version", "0.1.0"),
                param[str]("X-APIMatic-Gen-Version", "4.0.0"),
                param[str]("X-APIMatic-OS", OPERATING_SYSTEM),
                param[str]("X-APIMatic-Runtime", PYTHON_RUNTIME),
            ],
        )
        if sigv4 is None:
            sigv4 = os.environ.get("AMAZON_NETWORK_FIREWALL_SIGV4", "").strip() or None
        self._auth = AuthSchemes(
            sigv4=ApiKeyHeaderScheme("Authorization", sigv4) if sigv4 is not None else UnconfiguredAuthScheme("sigv4")
        )

    @cached_property
    def aws_network_firewall(self) -> AwsNetworkFirewall:
        return AwsNetworkFirewall(self._raw_client, self._server, self._auth)

    @cached_property
    def container_association(self) -> ContainerAssociation:
        return ContainerAssociation(self._raw_client, self._server, self._auth)

    @cached_property
    def firewall_policy_v2_api(self) -> FirewallPolicyV2Api:
        return FirewallPolicyV2Api(self._raw_client, self._server, self._auth)

    @cached_property
    def network_firewall_transit_gateway_attachment(self) -> NetworkFirewallTransitGatewayAttachment:
        return NetworkFirewallTransitGatewayAttachment(self._raw_client, self._server, self._auth)

    @cached_property
    def operations(self) -> Operations:
        return Operations(self._raw_client, self._server, self._auth)

    @cached_property
    def proxy_api(self) -> ProxyApi:
        return ProxyApi(self._raw_client, self._server, self._auth)

    @cached_property
    def proxy_configuration_api(self) -> ProxyConfigurationApi:
        return ProxyConfigurationApi(self._raw_client, self._server, self._auth)

    @cached_property
    def proxy_rule_api(self) -> ProxyRuleApi:
        return ProxyRuleApi(self._raw_client, self._server, self._auth)

    @cached_property
    def proxy_rule_group_api(self) -> ProxyRuleGroupApi:
        return ProxyRuleGroupApi(self._raw_client, self._server, self._auth)

    @cached_property
    def vpc_endpoint_association_api(self) -> VpcEndpointAssociationApi:
        return VpcEndpointAssociationApi(self._raw_client, self._server, self._auth)

    def close(self) -> None:
        self._raw_client.http_client.close()

    def __enter__(self) -> Self:
        return self

    def __exit__(
        self, exc_type: type[BaseException] | None, exc: BaseException | None, exc_tb: TracebackType | None
    ) -> None:
        self.close()


Client = AmazonNetworkFirewallClient
