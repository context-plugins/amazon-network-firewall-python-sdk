from __future__ import annotations

from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_empty_response,
    empty_response,
    param,
    unwrap,
)
from ..errors.create_proxy_rules_error import CreateProxyRulesErrorBody, create_proxy_rules_error_mapper
from ..errors.delete_proxy_rules_error import DeleteProxyRulesErrorBody, delete_proxy_rules_error_mapper
from ..errors.describe_proxy_rule_error import DescribeProxyRuleErrorBody, describe_proxy_rule_error_mapper
from ..errors.update_proxy_rule_error import UpdateProxyRuleErrorBody, update_proxy_rule_error_mapper
from ..models.enums.x_amz_target_aws_network_firewall_proxy_rule_api import (
    XAmzTargetAwsNetworkFirewallProxyRuleApiOrStr,
)
from ..models.enums.x_amz_target_delete_proxy_rules import XAmzTargetDeleteProxyRulesOrStr
from ..models.enums.x_amz_target_describe_proxy_rule import XAmzTargetDescribeProxyRuleOrStr
from ..models.enums.x_amz_target_update_proxy_rule import XAmzTargetUpdateProxyRuleOrStr
from ..server.server import Server


class ProxyRuleApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ProxyRuleApiWithRawResponse(client, server, auth)

    def create_proxy_rules(
        self,
        x_amz_target: XAmzTargetAwsNetworkFirewallProxyRuleApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates Network Firewall ProxyRule resources. Attaches new proxy rule(s) to an existing proxy rule group. To
        retrieve information about individual proxy rules, use DescribeProxyRuleGroup and DescribeProxyRule.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidRequestException; ThrottlingException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_proxy_rules(x_amz_target, request_options=request_options))

    def delete_proxy_rules(
        self, x_amz_target: XAmzTargetDeleteProxyRulesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Deletes the specified ProxyRule(s). currently attached to a ProxyRuleGroup

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidRequestException; ResourceNotFoundException; ThrottlingException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_proxy_rules(x_amz_target, request_options=request_options))

    def describe_proxy_rule(
        self, x_amz_target: XAmzTargetDescribeProxyRuleOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns the data objects for the specified proxy configuration for the specified proxy rule group.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidRequestException; ResourceNotFoundException; ThrottlingException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_proxy_rule(x_amz_target, request_options=request_options))

    def update_proxy_rule(
        self, x_amz_target: XAmzTargetUpdateProxyRuleOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Updates the properties of the specified proxy rule.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidRequestException; ResourceNotFoundException; ThrottlingException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.update_proxy_rule(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> ProxyRuleApiWithRawResponse:
        return self._with_raw_response


class AsyncProxyRuleApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncProxyRuleApiWithRawResponse(client, server, auth)

    async def create_proxy_rules(
        self,
        x_amz_target: XAmzTargetAwsNetworkFirewallProxyRuleApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates Network Firewall ProxyRule resources. Attaches new proxy rule(s) to an existing proxy rule group. To
        retrieve information about individual proxy rules, use DescribeProxyRuleGroup and DescribeProxyRule.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidRequestException; ThrottlingException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_proxy_rules(x_amz_target, request_options=request_options))

    async def delete_proxy_rules(
        self, x_amz_target: XAmzTargetDeleteProxyRulesOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Deletes the specified ProxyRule(s). currently attached to a ProxyRuleGroup

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidRequestException; ResourceNotFoundException; ThrottlingException
                ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_proxy_rules(x_amz_target, request_options=request_options))

    async def describe_proxy_rule(
        self,
        x_amz_target: XAmzTargetDescribeProxyRuleOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the data objects for the specified proxy configuration for the specified proxy rule group.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidRequestException; ResourceNotFoundException; ThrottlingException
                ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_proxy_rule(x_amz_target, request_options=request_options))

    async def update_proxy_rule(
        self, x_amz_target: XAmzTargetUpdateProxyRuleOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Updates the properties of the specified proxy rule.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidRequestException; ResourceNotFoundException; ThrottlingException
                ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.update_proxy_rule(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncProxyRuleApiWithRawResponse:
        return self._with_raw_response


class ProxyRuleApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_proxy_rules(
        self,
        x_amz_target: XAmzTargetAwsNetworkFirewallProxyRuleApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateProxyRulesErrorBody]:
        """Creates Network Firewall ProxyRule resources. Attaches new proxy rule(s) to an existing proxy rule group. To
        retrieve information about individual proxy rules, use DescribeProxyRuleGroup and DescribeProxyRule.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateProxyRules"),
            headers=[
                param[XAmzTargetAwsNetworkFirewallProxyRuleApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_proxy_rules_error_mapper,
            request_options=request_options,
        )

    def delete_proxy_rules(
        self, x_amz_target: XAmzTargetDeleteProxyRulesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteProxyRulesErrorBody]:
        """Deletes the specified ProxyRule(s). currently attached to a ProxyRuleGroup

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteProxyRules"),
            headers=[
                param[XAmzTargetDeleteProxyRulesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_proxy_rules_error_mapper,
            request_options=request_options,
        )

    def describe_proxy_rule(
        self, x_amz_target: XAmzTargetDescribeProxyRuleOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribeProxyRuleErrorBody]:
        """Returns the data objects for the specified proxy configuration for the specified proxy rule group.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeProxyRule"),
            headers=[
                param[XAmzTargetDescribeProxyRuleOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_proxy_rule_error_mapper,
            request_options=request_options,
        )

    def update_proxy_rule(
        self, x_amz_target: XAmzTargetUpdateProxyRuleOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateProxyRuleErrorBody]:
        """Updates the properties of the specified proxy rule.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateProxyRule"),
            headers=[
                param[XAmzTargetUpdateProxyRuleOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_proxy_rule_error_mapper,
            request_options=request_options,
        )


class AsyncProxyRuleApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_proxy_rules(
        self,
        x_amz_target: XAmzTargetAwsNetworkFirewallProxyRuleApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateProxyRulesErrorBody]:
        """Creates Network Firewall ProxyRule resources. Attaches new proxy rule(s) to an existing proxy rule group. To
        retrieve information about individual proxy rules, use DescribeProxyRuleGroup and DescribeProxyRule.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateProxyRules"),
            headers=[
                param[XAmzTargetAwsNetworkFirewallProxyRuleApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_proxy_rules_error_mapper,
            request_options=request_options,
        )

    async def delete_proxy_rules(
        self, x_amz_target: XAmzTargetDeleteProxyRulesOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteProxyRulesErrorBody]:
        """Deletes the specified ProxyRule(s). currently attached to a ProxyRuleGroup

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteProxyRules"),
            headers=[
                param[XAmzTargetDeleteProxyRulesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_proxy_rules_error_mapper,
            request_options=request_options,
        )

    async def describe_proxy_rule(
        self,
        x_amz_target: XAmzTargetDescribeProxyRuleOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeProxyRuleErrorBody]:
        """Returns the data objects for the specified proxy configuration for the specified proxy rule group.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeProxyRule"),
            headers=[
                param[XAmzTargetDescribeProxyRuleOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_proxy_rule_error_mapper,
            request_options=request_options,
        )

    async def update_proxy_rule(
        self, x_amz_target: XAmzTargetUpdateProxyRuleOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateProxyRuleErrorBody]:
        """Updates the properties of the specified proxy rule.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateProxyRule"),
            headers=[
                param[XAmzTargetUpdateProxyRuleOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_proxy_rule_error_mapper,
            request_options=request_options,
        )
