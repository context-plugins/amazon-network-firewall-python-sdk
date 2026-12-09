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
from ..errors.create_proxy_error import CreateProxyErrorBody, create_proxy_error_mapper
from ..errors.delete_proxy_error import DeleteProxyErrorBody, delete_proxy_error_mapper
from ..errors.describe_proxy_error import DescribeProxyErrorBody, describe_proxy_error_mapper
from ..errors.list_proxies_error import ListProxiesErrorBody, list_proxies_error_mapper
from ..errors.update_proxy_error import UpdateProxyErrorBody, update_proxy_error_mapper
from ..models.enums.x_amz_target_aws_network_firewall_proxy_api import XAmzTargetAwsNetworkFirewallProxyApiOrStr
from ..models.enums.x_amz_target_delete_proxy import XAmzTargetDeleteProxyOrStr
from ..models.enums.x_amz_target_describe_proxy import XAmzTargetDescribeProxyOrStr
from ..models.enums.x_amz_target_list_proxies import XAmzTargetListProxiesOrStr
from ..models.enums.x_amz_target_update_proxy import XAmzTargetUpdateProxyOrStr
from ..server.server import Server


class ProxyApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ProxyApiWithRawResponse(client, server, auth)

    def create_proxy(
        self,
        x_amz_target: XAmzTargetAwsNetworkFirewallProxyApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates an Network Firewall Proxy Attaches a Proxy configuration to a NAT Gateway. To manage a proxy's tags,
        use the standard Amazon Web Services resource tagging operations, ListTagsForResource, TagResource, and
        UntagResource. To retrieve information about proxies, use ListProxies and DescribeProxy.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidRequestException; LimitExceededException; ResourceNotFoundException;
                ThrottlingException; UnsupportedOperationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_proxy(x_amz_target, request_options=request_options))

    def delete_proxy(
        self, x_amz_target: XAmzTargetDeleteProxyOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Deletes the specified Proxy. Detaches a Proxy configuration from a NAT Gateway.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidRequestException; ResourceNotFoundException; ThrottlingException;
                UnsupportedOperationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_proxy(x_amz_target, request_options=request_options))

    def describe_proxy(
        self, x_amz_target: XAmzTargetDescribeProxyOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns the data objects for the specified proxy.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidRequestException; ResourceNotFoundException; ThrottlingException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_proxy(x_amz_target, request_options=request_options))

    def list_proxies(
        self, x_amz_target: XAmzTargetListProxiesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Retrieves the metadata for the proxies that you have defined. Depending on your setting for max results and
        the number of proxies, a single call might not return the full list.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidRequestException; ThrottlingException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_proxies(x_amz_target, request_options=request_options))

    def update_proxy(
        self, x_amz_target: XAmzTargetUpdateProxyOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Updates the properties of the specified proxy.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidRequestException; ResourceNotFoundException; ThrottlingException;
                UnsupportedOperationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.update_proxy(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> ProxyApiWithRawResponse:
        return self._with_raw_response


class AsyncProxyApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncProxyApiWithRawResponse(client, server, auth)

    async def create_proxy(
        self,
        x_amz_target: XAmzTargetAwsNetworkFirewallProxyApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates an Network Firewall Proxy Attaches a Proxy configuration to a NAT Gateway. To manage a proxy's tags,
        use the standard Amazon Web Services resource tagging operations, ListTagsForResource, TagResource, and
        UntagResource. To retrieve information about proxies, use ListProxies and DescribeProxy.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidRequestException; LimitExceededException; ResourceNotFoundException;
                ThrottlingException; UnsupportedOperationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_proxy(x_amz_target, request_options=request_options))

    async def delete_proxy(
        self, x_amz_target: XAmzTargetDeleteProxyOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Deletes the specified Proxy. Detaches a Proxy configuration from a NAT Gateway.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidRequestException; ResourceNotFoundException; ThrottlingException;
                UnsupportedOperationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_proxy(x_amz_target, request_options=request_options))

    async def describe_proxy(
        self, x_amz_target: XAmzTargetDescribeProxyOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Returns the data objects for the specified proxy.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidRequestException; ResourceNotFoundException; ThrottlingException
                ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_proxy(x_amz_target, request_options=request_options))

    async def list_proxies(
        self, x_amz_target: XAmzTargetListProxiesOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Retrieves the metadata for the proxies that you have defined. Depending on your setting for max results and
        the number of proxies, a single call might not return the full list.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidRequestException; ThrottlingException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.list_proxies(x_amz_target, request_options=request_options))

    async def update_proxy(
        self, x_amz_target: XAmzTargetUpdateProxyOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Updates the properties of the specified proxy.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidRequestException; ResourceNotFoundException; ThrottlingException;
                UnsupportedOperationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.update_proxy(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncProxyApiWithRawResponse:
        return self._with_raw_response


class ProxyApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_proxy(
        self,
        x_amz_target: XAmzTargetAwsNetworkFirewallProxyApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateProxyErrorBody]:
        """Creates an Network Firewall Proxy Attaches a Proxy configuration to a NAT Gateway. To manage a proxy's tags,
        use the standard Amazon Web Services resource tagging operations, ListTagsForResource, TagResource, and
        UntagResource. To retrieve information about proxies, use ListProxies and DescribeProxy.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateProxy"),
            headers=[
                param[XAmzTargetAwsNetworkFirewallProxyApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_proxy_error_mapper,
            request_options=request_options,
        )

    def delete_proxy(
        self, x_amz_target: XAmzTargetDeleteProxyOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteProxyErrorBody]:
        """Deletes the specified Proxy. Detaches a Proxy configuration from a NAT Gateway.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteProxy"),
            headers=[
                param[XAmzTargetDeleteProxyOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_proxy_error_mapper,
            request_options=request_options,
        )

    def describe_proxy(
        self, x_amz_target: XAmzTargetDescribeProxyOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribeProxyErrorBody]:
        """Returns the data objects for the specified proxy.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeProxy"),
            headers=[
                param[XAmzTargetDescribeProxyOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_proxy_error_mapper,
            request_options=request_options,
        )

    def list_proxies(
        self, x_amz_target: XAmzTargetListProxiesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListProxiesErrorBody]:
        """Retrieves the metadata for the proxies that you have defined. Depending on your setting for max results and
        the number of proxies, a single call might not return the full list.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListProxies"),
            headers=[
                param[XAmzTargetListProxiesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_proxies_error_mapper,
            request_options=request_options,
        )

    def update_proxy(
        self, x_amz_target: XAmzTargetUpdateProxyOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateProxyErrorBody]:
        """Updates the properties of the specified proxy.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateProxy"),
            headers=[
                param[XAmzTargetUpdateProxyOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_proxy_error_mapper,
            request_options=request_options,
        )


class AsyncProxyApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_proxy(
        self,
        x_amz_target: XAmzTargetAwsNetworkFirewallProxyApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateProxyErrorBody]:
        """Creates an Network Firewall Proxy Attaches a Proxy configuration to a NAT Gateway. To manage a proxy's tags,
        use the standard Amazon Web Services resource tagging operations, ListTagsForResource, TagResource, and
        UntagResource. To retrieve information about proxies, use ListProxies and DescribeProxy.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateProxy"),
            headers=[
                param[XAmzTargetAwsNetworkFirewallProxyApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_proxy_error_mapper,
            request_options=request_options,
        )

    async def delete_proxy(
        self, x_amz_target: XAmzTargetDeleteProxyOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteProxyErrorBody]:
        """Deletes the specified Proxy. Detaches a Proxy configuration from a NAT Gateway.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteProxy"),
            headers=[
                param[XAmzTargetDeleteProxyOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_proxy_error_mapper,
            request_options=request_options,
        )

    async def describe_proxy(
        self, x_amz_target: XAmzTargetDescribeProxyOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribeProxyErrorBody]:
        """Returns the data objects for the specified proxy.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeProxy"),
            headers=[
                param[XAmzTargetDescribeProxyOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_proxy_error_mapper,
            request_options=request_options,
        )

    async def list_proxies(
        self, x_amz_target: XAmzTargetListProxiesOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListProxiesErrorBody]:
        """Retrieves the metadata for the proxies that you have defined. Depending on your setting for max results and
        the number of proxies, a single call might not return the full list.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListProxies"),
            headers=[
                param[XAmzTargetListProxiesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_proxies_error_mapper,
            request_options=request_options,
        )

    async def update_proxy(
        self, x_amz_target: XAmzTargetUpdateProxyOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateProxyErrorBody]:
        """Updates the properties of the specified proxy.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateProxy"),
            headers=[
                param[XAmzTargetUpdateProxyOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_proxy_error_mapper,
            request_options=request_options,
        )
