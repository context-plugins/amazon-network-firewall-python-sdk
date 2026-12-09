from __future__ import annotations

import os
from collections.abc import Awaitable, Callable, Sequence
from functools import cached_property
from types import TracebackType

from typing_extensions import Self

from .apis.aws_network_firewall import AsyncAwsNetworkFirewall
from .apis.container_association import AsyncContainerAssociation
from .apis.firewall_policy_v2_api import AsyncFirewallPolicyV2Api
from .apis.network_firewall_transit_gateway_attachment import AsyncNetworkFirewallTransitGatewayAttachment
from .apis.operations import AsyncOperations
from .apis.proxy_api import AsyncProxyApi
from .apis.proxy_configuration_api import AsyncProxyConfigurationApi
from .apis.proxy_rule_api import AsyncProxyRuleApi
from .apis.proxy_rule_group_api import AsyncProxyRuleGroupApi
from .apis.vpc_endpoint_association_api import AsyncVpcEndpointAssociationApi
from .auth import AsyncAuthSchemes
from .base_client import DEFAULT_TIMEOUT, BaseAmazonNetworkFirewallClient
from .core import (
    OPERATING_SYSTEM,
    PYTHON_RUNTIME,
    AsyncApiKeyHeaderScheme,
    AsyncHttpClient,
    AsyncHttpx2Client,
    AsyncRawClient,
    AsyncSdkHook,
    AsyncSdkHooksDict,
    LoggingOptionsOrDict,
    RetryOptionsOrDict,
    UnconfiguredAuthScheme,
    param,
)


class AsyncAmazonNetworkFirewallClient(BaseAmazonNetworkFirewallClient[AsyncRawClient]):
    def __init__(
        self,
        *,
        base_url: str | None = None,
        timeout: float = DEFAULT_TIMEOUT,
        retry_options: int | RetryOptionsOrDict | None = None,
        logging_options: LoggingOptionsOrDict | None = None,
        hooks: Sequence[AsyncSdkHook] | AsyncSdkHooksDict | None = None,
        custom_async_http_client: AsyncHttpClient | None = None,
        sigv4: str | Callable[[], Awaitable[str]] | None = None,
    ) -> None:
        super().__init__(
            base_url=base_url, timeout=timeout, retry_options=retry_options, logging_options=logging_options
        )
        self._raw_client = AsyncRawClient(
            http_client=(
                custom_async_http_client if custom_async_http_client is not None else AsyncHttpx2Client(timeout=timeout)
            ),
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
        self._auth = AsyncAuthSchemes(
            sigv4=(
                AsyncApiKeyHeaderScheme("Authorization", sigv4)
                if sigv4 is not None
                else UnconfiguredAuthScheme("sigv4")
            ),
        )

    @cached_property
    def aws_network_firewall(self) -> AsyncAwsNetworkFirewall:
        return AsyncAwsNetworkFirewall(self._raw_client, self._server, self._auth)

    @cached_property
    def container_association(self) -> AsyncContainerAssociation:
        return AsyncContainerAssociation(self._raw_client, self._server, self._auth)

    @cached_property
    def firewall_policy_v2_api(self) -> AsyncFirewallPolicyV2Api:
        return AsyncFirewallPolicyV2Api(self._raw_client, self._server, self._auth)

    @cached_property
    def network_firewall_transit_gateway_attachment(self) -> AsyncNetworkFirewallTransitGatewayAttachment:
        return AsyncNetworkFirewallTransitGatewayAttachment(self._raw_client, self._server, self._auth)

    @cached_property
    def operations(self) -> AsyncOperations:
        return AsyncOperations(self._raw_client, self._server, self._auth)

    @cached_property
    def proxy_api(self) -> AsyncProxyApi:
        return AsyncProxyApi(self._raw_client, self._server, self._auth)

    @cached_property
    def proxy_configuration_api(self) -> AsyncProxyConfigurationApi:
        return AsyncProxyConfigurationApi(self._raw_client, self._server, self._auth)

    @cached_property
    def proxy_rule_api(self) -> AsyncProxyRuleApi:
        return AsyncProxyRuleApi(self._raw_client, self._server, self._auth)

    @cached_property
    def proxy_rule_group_api(self) -> AsyncProxyRuleGroupApi:
        return AsyncProxyRuleGroupApi(self._raw_client, self._server, self._auth)

    @cached_property
    def vpc_endpoint_association_api(self) -> AsyncVpcEndpointAssociationApi:
        return AsyncVpcEndpointAssociationApi(self._raw_client, self._server, self._auth)

    async def aclose(self) -> None:
        await self._raw_client.http_client.aclose()

    async def __aenter__(self) -> Self:
        return self

    async def __aexit__(
        self, exc_type: type[BaseException] | None, exc: BaseException | None, exc_tb: TracebackType | None
    ) -> None:
        await self.aclose()


AsyncClient = AsyncAmazonNetworkFirewallClient
