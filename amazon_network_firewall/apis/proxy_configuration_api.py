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
from ..errors.create_proxy_configuration_error import (
    CreateProxyConfigurationErrorBody,
    create_proxy_configuration_error_mapper,
)
from ..errors.delete_proxy_configuration_error import (
    DeleteProxyConfigurationErrorBody,
    delete_proxy_configuration_error_mapper,
)
from ..errors.describe_proxy_configuration_error import (
    DescribeProxyConfigurationErrorBody,
    describe_proxy_configuration_error_mapper,
)
from ..errors.list_proxy_configurations_error import (
    ListProxyConfigurationsErrorBody,
    list_proxy_configurations_error_mapper,
)
from ..errors.update_proxy_configuration_error import (
    UpdateProxyConfigurationErrorBody,
    update_proxy_configuration_error_mapper,
)
from ..models.enums.x_amz_target_aws_network_firewall_proxy_configuration_api import (
    XAmzTargetAwsNetworkFirewallProxyConfigurationApiOrStr,
)
from ..models.enums.x_amz_target_delete_proxy_configuration import XAmzTargetDeleteProxyConfigurationOrStr
from ..models.enums.x_amz_target_describe_proxy_configuration import XAmzTargetDescribeProxyConfigurationOrStr
from ..models.enums.x_amz_target_list_proxy_configurations import XAmzTargetListProxyConfigurationsOrStr
from ..models.enums.x_amz_target_update_proxy_configuration import XAmzTargetUpdateProxyConfigurationOrStr
from ..server.server import Server


class ProxyConfigurationApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ProxyConfigurationApiWithRawResponse(client, server, auth)

    def create_proxy_configuration(
        self,
        x_amz_target: XAmzTargetAwsNetworkFirewallProxyConfigurationApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates an Network Firewall ProxyConfiguration A Proxy Configuration defines the monitoring and protection
        behavior for a Proxy. The details of the behavior are defined in the rule groups that you add to your
        configuration. To manage a proxy configuration's tags, use the standard Amazon Web Services resource tagging
        operations, ListTagsForResource, TagResource, and UntagResource. To retrieve information about proxies, use
        ListProxyConfigurations and DescribeProxyConfiguration.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidRequestException; LimitExceededException; ResourceNotFoundException;
                ThrottlingException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_proxy_configuration(x_amz_target, request_options=request_options))

    def delete_proxy_configuration(
        self,
        x_amz_target: XAmzTargetDeleteProxyConfigurationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified ProxyConfiguration.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidRequestException; ResourceNotFoundException; ThrottlingException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_proxy_configuration(x_amz_target, request_options=request_options))

    def describe_proxy_configuration(
        self,
        x_amz_target: XAmzTargetDescribeProxyConfigurationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the data objects for the specified proxy configuration.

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
            self._with_raw_response.describe_proxy_configuration(x_amz_target, request_options=request_options)
        )

    def list_proxy_configurations(
        self,
        x_amz_target: XAmzTargetListProxyConfigurationsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves the metadata for the proxy configuration that you have defined. Depending on your setting for max
        results and the number of proxy configurations, a single call might not return the full list.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidRequestException; ResourceNotFoundException; ThrottlingException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_proxy_configurations(x_amz_target, request_options=request_options))

    def update_proxy_configuration(
        self,
        x_amz_target: XAmzTargetUpdateProxyConfigurationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Updates the properties of the specified proxy configuration.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidRequestException; ResourceNotFoundException; ThrottlingException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.update_proxy_configuration(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> ProxyConfigurationApiWithRawResponse:
        return self._with_raw_response


class AsyncProxyConfigurationApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncProxyConfigurationApiWithRawResponse(client, server, auth)

    async def create_proxy_configuration(
        self,
        x_amz_target: XAmzTargetAwsNetworkFirewallProxyConfigurationApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates an Network Firewall ProxyConfiguration A Proxy Configuration defines the monitoring and protection
        behavior for a Proxy. The details of the behavior are defined in the rule groups that you add to your
        configuration. To manage a proxy configuration's tags, use the standard Amazon Web Services resource tagging
        operations, ListTagsForResource, TagResource, and UntagResource. To retrieve information about proxies, use
        ListProxyConfigurations and DescribeProxyConfiguration.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidRequestException; LimitExceededException; ResourceNotFoundException;
                ThrottlingException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.create_proxy_configuration(x_amz_target, request_options=request_options)
        )

    async def delete_proxy_configuration(
        self,
        x_amz_target: XAmzTargetDeleteProxyConfigurationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified ProxyConfiguration.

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
            await self._with_raw_response.delete_proxy_configuration(x_amz_target, request_options=request_options)
        )

    async def describe_proxy_configuration(
        self,
        x_amz_target: XAmzTargetDescribeProxyConfigurationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the data objects for the specified proxy configuration.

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
            await self._with_raw_response.describe_proxy_configuration(x_amz_target, request_options=request_options)
        )

    async def list_proxy_configurations(
        self,
        x_amz_target: XAmzTargetListProxyConfigurationsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves the metadata for the proxy configuration that you have defined. Depending on your setting for max
        results and the number of proxy configurations, a single call might not return the full list.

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
            await self._with_raw_response.list_proxy_configurations(x_amz_target, request_options=request_options)
        )

    async def update_proxy_configuration(
        self,
        x_amz_target: XAmzTargetUpdateProxyConfigurationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Updates the properties of the specified proxy configuration.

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
            await self._with_raw_response.update_proxy_configuration(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncProxyConfigurationApiWithRawResponse:
        return self._with_raw_response


class ProxyConfigurationApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_proxy_configuration(
        self,
        x_amz_target: XAmzTargetAwsNetworkFirewallProxyConfigurationApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateProxyConfigurationErrorBody]:
        """Creates an Network Firewall ProxyConfiguration A Proxy Configuration defines the monitoring and protection
        behavior for a Proxy. The details of the behavior are defined in the rule groups that you add to your
        configuration. To manage a proxy configuration's tags, use the standard Amazon Web Services resource tagging
        operations, ListTagsForResource, TagResource, and UntagResource. To retrieve information about proxies, use
        ListProxyConfigurations and DescribeProxyConfiguration.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateProxyConfiguration"),
            headers=[
                param[XAmzTargetAwsNetworkFirewallProxyConfigurationApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_proxy_configuration_error_mapper,
            request_options=request_options,
        )

    def delete_proxy_configuration(
        self,
        x_amz_target: XAmzTargetDeleteProxyConfigurationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteProxyConfigurationErrorBody]:
        """Deletes the specified ProxyConfiguration.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteProxyConfiguration"),
            headers=[
                param[XAmzTargetDeleteProxyConfigurationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_proxy_configuration_error_mapper,
            request_options=request_options,
        )

    def describe_proxy_configuration(
        self,
        x_amz_target: XAmzTargetDescribeProxyConfigurationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeProxyConfigurationErrorBody]:
        """Returns the data objects for the specified proxy configuration.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeProxyConfiguration"),
            headers=[
                param[XAmzTargetDescribeProxyConfigurationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_proxy_configuration_error_mapper,
            request_options=request_options,
        )

    def list_proxy_configurations(
        self,
        x_amz_target: XAmzTargetListProxyConfigurationsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListProxyConfigurationsErrorBody]:
        """Retrieves the metadata for the proxy configuration that you have defined. Depending on your setting for max
        results and the number of proxy configurations, a single call might not return the full list.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListProxyConfigurations"),
            headers=[
                param[XAmzTargetListProxyConfigurationsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_proxy_configurations_error_mapper,
            request_options=request_options,
        )

    def update_proxy_configuration(
        self,
        x_amz_target: XAmzTargetUpdateProxyConfigurationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateProxyConfigurationErrorBody]:
        """Updates the properties of the specified proxy configuration.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateProxyConfiguration"),
            headers=[
                param[XAmzTargetUpdateProxyConfigurationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_proxy_configuration_error_mapper,
            request_options=request_options,
        )


class AsyncProxyConfigurationApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_proxy_configuration(
        self,
        x_amz_target: XAmzTargetAwsNetworkFirewallProxyConfigurationApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateProxyConfigurationErrorBody]:
        """Creates an Network Firewall ProxyConfiguration A Proxy Configuration defines the monitoring and protection
        behavior for a Proxy. The details of the behavior are defined in the rule groups that you add to your
        configuration. To manage a proxy configuration's tags, use the standard Amazon Web Services resource tagging
        operations, ListTagsForResource, TagResource, and UntagResource. To retrieve information about proxies, use
        ListProxyConfigurations and DescribeProxyConfiguration.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateProxyConfiguration"),
            headers=[
                param[XAmzTargetAwsNetworkFirewallProxyConfigurationApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_proxy_configuration_error_mapper,
            request_options=request_options,
        )

    async def delete_proxy_configuration(
        self,
        x_amz_target: XAmzTargetDeleteProxyConfigurationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteProxyConfigurationErrorBody]:
        """Deletes the specified ProxyConfiguration.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteProxyConfiguration"),
            headers=[
                param[XAmzTargetDeleteProxyConfigurationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_proxy_configuration_error_mapper,
            request_options=request_options,
        )

    async def describe_proxy_configuration(
        self,
        x_amz_target: XAmzTargetDescribeProxyConfigurationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeProxyConfigurationErrorBody]:
        """Returns the data objects for the specified proxy configuration.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeProxyConfiguration"),
            headers=[
                param[XAmzTargetDescribeProxyConfigurationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_proxy_configuration_error_mapper,
            request_options=request_options,
        )

    async def list_proxy_configurations(
        self,
        x_amz_target: XAmzTargetListProxyConfigurationsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListProxyConfigurationsErrorBody]:
        """Retrieves the metadata for the proxy configuration that you have defined. Depending on your setting for max
        results and the number of proxy configurations, a single call might not return the full list.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListProxyConfigurations"),
            headers=[
                param[XAmzTargetListProxyConfigurationsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_proxy_configurations_error_mapper,
            request_options=request_options,
        )

    async def update_proxy_configuration(
        self,
        x_amz_target: XAmzTargetUpdateProxyConfigurationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateProxyConfigurationErrorBody]:
        """Updates the properties of the specified proxy configuration.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateProxyConfiguration"),
            headers=[
                param[XAmzTargetUpdateProxyConfigurationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_proxy_configuration_error_mapper,
            request_options=request_options,
        )
