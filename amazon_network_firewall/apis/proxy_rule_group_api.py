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
from ..errors.create_proxy_rule_group_error import CreateProxyRuleGroupErrorBody, create_proxy_rule_group_error_mapper
from ..errors.delete_proxy_rule_group_error import DeleteProxyRuleGroupErrorBody, delete_proxy_rule_group_error_mapper
from ..errors.describe_proxy_rule_group_error import (
    DescribeProxyRuleGroupErrorBody,
    describe_proxy_rule_group_error_mapper,
)
from ..errors.list_proxy_rule_groups_error import ListProxyRuleGroupsErrorBody, list_proxy_rule_groups_error_mapper
from ..models.enums.x_amz_target_aws_network_firewall_proxy_rule_group_api import (
    XAmzTargetAwsNetworkFirewallProxyRuleGroupApiOrStr,
)
from ..models.enums.x_amz_target_delete_proxy_rule_group import XAmzTargetDeleteProxyRuleGroupOrStr
from ..models.enums.x_amz_target_describe_proxy_rule_group import XAmzTargetDescribeProxyRuleGroupOrStr
from ..models.enums.x_amz_target_list_proxy_rule_groups import XAmzTargetListProxyRuleGroupsOrStr
from ..server.server import Server


class ProxyRuleGroupApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ProxyRuleGroupApiWithRawResponse(client, server, auth)

    def create_proxy_rule_group(
        self,
        x_amz_target: XAmzTargetAwsNetworkFirewallProxyRuleGroupApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates an Network Firewall ProxyRuleGroup Collections of related proxy filtering rules. Rule groups help you
        manage and reuse sets of rules across multiple proxy configurations. To manage a proxy rule group's tags, use
        the standard Amazon Web Services resource tagging operations, ListTagsForResource, TagResource, and
        UntagResource. To retrieve information about proxy rule groups, use ListProxyRuleGroups and
        DescribeProxyRuleGroup. To retrieve information about individual proxy rules, use DescribeProxyRuleGroup and
        DescribeProxyRule.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidRequestException; LimitExceededException; ThrottlingException ``error``
                is ``RawError``."""
        return unwrap(self._with_raw_response.create_proxy_rule_group(x_amz_target, request_options=request_options))

    def delete_proxy_rule_group(
        self, x_amz_target: XAmzTargetDeleteProxyRuleGroupOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Deletes the specified ProxyRuleGroup.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidRequestException; ResourceNotFoundException; ThrottlingException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_proxy_rule_group(x_amz_target, request_options=request_options))

    def describe_proxy_rule_group(
        self,
        x_amz_target: XAmzTargetDescribeProxyRuleGroupOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the data objects for the specified proxy rule group.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidRequestException; ResourceNotFoundException; ThrottlingException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_proxy_rule_group(x_amz_target, request_options=request_options))

    def list_proxy_rule_groups(
        self, x_amz_target: XAmzTargetListProxyRuleGroupsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Retrieves the metadata for the proxy rule groups that you have defined. Depending on your setting for max
        results and the number of proxy rule groups, a single call might not return the full list.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidRequestException; ResourceNotFoundException; ThrottlingException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_proxy_rule_groups(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> ProxyRuleGroupApiWithRawResponse:
        return self._with_raw_response


class AsyncProxyRuleGroupApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncProxyRuleGroupApiWithRawResponse(client, server, auth)

    async def create_proxy_rule_group(
        self,
        x_amz_target: XAmzTargetAwsNetworkFirewallProxyRuleGroupApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates an Network Firewall ProxyRuleGroup Collections of related proxy filtering rules. Rule groups help you
        manage and reuse sets of rules across multiple proxy configurations. To manage a proxy rule group's tags, use
        the standard Amazon Web Services resource tagging operations, ListTagsForResource, TagResource, and
        UntagResource. To retrieve information about proxy rule groups, use ListProxyRuleGroups and
        DescribeProxyRuleGroup. To retrieve information about individual proxy rules, use DescribeProxyRuleGroup and
        DescribeProxyRule.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidRequestException; LimitExceededException; ThrottlingException ``error``
                is ``RawError``."""
        return unwrap(
            await self._with_raw_response.create_proxy_rule_group(x_amz_target, request_options=request_options)
        )

    async def delete_proxy_rule_group(
        self,
        x_amz_target: XAmzTargetDeleteProxyRuleGroupOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified ProxyRuleGroup.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidRequestException; ResourceNotFoundException; ThrottlingException
                ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.delete_proxy_rule_group(x_amz_target, request_options=request_options)
        )

    async def describe_proxy_rule_group(
        self,
        x_amz_target: XAmzTargetDescribeProxyRuleGroupOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the data objects for the specified proxy rule group.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidRequestException; ResourceNotFoundException; ThrottlingException
                ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_proxy_rule_group(x_amz_target, request_options=request_options)
        )

    async def list_proxy_rule_groups(
        self,
        x_amz_target: XAmzTargetListProxyRuleGroupsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves the metadata for the proxy rule groups that you have defined. Depending on your setting for max
        results and the number of proxy rule groups, a single call might not return the full list.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidRequestException; ResourceNotFoundException; ThrottlingException
                ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_proxy_rule_groups(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncProxyRuleGroupApiWithRawResponse:
        return self._with_raw_response


class ProxyRuleGroupApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_proxy_rule_group(
        self,
        x_amz_target: XAmzTargetAwsNetworkFirewallProxyRuleGroupApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateProxyRuleGroupErrorBody]:
        """Creates an Network Firewall ProxyRuleGroup Collections of related proxy filtering rules. Rule groups help you
        manage and reuse sets of rules across multiple proxy configurations. To manage a proxy rule group's tags, use
        the standard Amazon Web Services resource tagging operations, ListTagsForResource, TagResource, and
        UntagResource. To retrieve information about proxy rule groups, use ListProxyRuleGroups and
        DescribeProxyRuleGroup. To retrieve information about individual proxy rules, use DescribeProxyRuleGroup and
        DescribeProxyRule.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateProxyRuleGroup"),
            headers=[
                param[XAmzTargetAwsNetworkFirewallProxyRuleGroupApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_proxy_rule_group_error_mapper,
            request_options=request_options,
        )

    def delete_proxy_rule_group(
        self, x_amz_target: XAmzTargetDeleteProxyRuleGroupOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteProxyRuleGroupErrorBody]:
        """Deletes the specified ProxyRuleGroup.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteProxyRuleGroup"),
            headers=[
                param[XAmzTargetDeleteProxyRuleGroupOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_proxy_rule_group_error_mapper,
            request_options=request_options,
        )

    def describe_proxy_rule_group(
        self,
        x_amz_target: XAmzTargetDescribeProxyRuleGroupOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeProxyRuleGroupErrorBody]:
        """Returns the data objects for the specified proxy rule group.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeProxyRuleGroup"),
            headers=[
                param[XAmzTargetDescribeProxyRuleGroupOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_proxy_rule_group_error_mapper,
            request_options=request_options,
        )

    def list_proxy_rule_groups(
        self, x_amz_target: XAmzTargetListProxyRuleGroupsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListProxyRuleGroupsErrorBody]:
        """Retrieves the metadata for the proxy rule groups that you have defined. Depending on your setting for max
        results and the number of proxy rule groups, a single call might not return the full list.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListProxyRuleGroups"),
            headers=[
                param[XAmzTargetListProxyRuleGroupsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_proxy_rule_groups_error_mapper,
            request_options=request_options,
        )


class AsyncProxyRuleGroupApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_proxy_rule_group(
        self,
        x_amz_target: XAmzTargetAwsNetworkFirewallProxyRuleGroupApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateProxyRuleGroupErrorBody]:
        """Creates an Network Firewall ProxyRuleGroup Collections of related proxy filtering rules. Rule groups help you
        manage and reuse sets of rules across multiple proxy configurations. To manage a proxy rule group's tags, use
        the standard Amazon Web Services resource tagging operations, ListTagsForResource, TagResource, and
        UntagResource. To retrieve information about proxy rule groups, use ListProxyRuleGroups and
        DescribeProxyRuleGroup. To retrieve information about individual proxy rules, use DescribeProxyRuleGroup and
        DescribeProxyRule.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateProxyRuleGroup"),
            headers=[
                param[XAmzTargetAwsNetworkFirewallProxyRuleGroupApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_proxy_rule_group_error_mapper,
            request_options=request_options,
        )

    async def delete_proxy_rule_group(
        self,
        x_amz_target: XAmzTargetDeleteProxyRuleGroupOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteProxyRuleGroupErrorBody]:
        """Deletes the specified ProxyRuleGroup.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteProxyRuleGroup"),
            headers=[
                param[XAmzTargetDeleteProxyRuleGroupOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_proxy_rule_group_error_mapper,
            request_options=request_options,
        )

    async def describe_proxy_rule_group(
        self,
        x_amz_target: XAmzTargetDescribeProxyRuleGroupOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeProxyRuleGroupErrorBody]:
        """Returns the data objects for the specified proxy rule group.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeProxyRuleGroup"),
            headers=[
                param[XAmzTargetDescribeProxyRuleGroupOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_proxy_rule_group_error_mapper,
            request_options=request_options,
        )

    async def list_proxy_rule_groups(
        self,
        x_amz_target: XAmzTargetListProxyRuleGroupsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListProxyRuleGroupsErrorBody]:
        """Retrieves the metadata for the proxy rule groups that you have defined. Depending on your setting for max
        results and the number of proxy rule groups, a single call might not return the full list.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListProxyRuleGroups"),
            headers=[
                param[XAmzTargetListProxyRuleGroupsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_proxy_rule_groups_error_mapper,
            request_options=request_options,
        )
