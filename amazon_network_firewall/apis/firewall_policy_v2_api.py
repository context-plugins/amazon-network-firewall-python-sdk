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
from ..errors.create_firewall_policy_v2_error import (
    CreateFirewallPolicyV2ErrorBody,
    create_firewall_policy_v2_error_mapper,
)
from ..errors.delete_firewall_policy_v2_error import (
    DeleteFirewallPolicyV2ErrorBody,
    delete_firewall_policy_v2_error_mapper,
)
from ..errors.describe_firewall_policy_v2_error import (
    DescribeFirewallPolicyV2ErrorBody,
    describe_firewall_policy_v2_error_mapper,
)
from ..errors.update_firewall_policy_v2_error import (
    UpdateFirewallPolicyV2ErrorBody,
    update_firewall_policy_v2_error_mapper,
)
from ..models.enums.x_amz_target_aws_network_firewall_firewall_policy_v2_api import (
    XAmzTargetAwsNetworkFirewallFirewallPolicyV2ApiOrStr,
)
from ..models.enums.x_amz_target_delete_firewall_policy_v2 import XAmzTargetDeleteFirewallPolicyV2OrStr
from ..models.enums.x_amz_target_describe_firewall_policy_v2 import XAmzTargetDescribeFirewallPolicyV2OrStr
from ..models.enums.x_amz_target_update_firewall_policy_v2 import XAmzTargetUpdateFirewallPolicyV2OrStr
from ..server.server import Server


class FirewallPolicyV2Api:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = FirewallPolicyV2ApiWithRawResponse(client, server, auth)

    def create_firewall_policy_v2(
        self,
        x_amz_target: XAmzTargetAwsNetworkFirewallFirewallPolicyV2ApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a Next Generation policy according to the specifications. A Next Generation policy defines the
        behavior of a firewall in a collection of firewall engine and IPS engine rule groups and other settings. You can
        use one firewall policy for multiple firewalls. For more information, see Next Generation policies in the
        Network Firewall Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InsufficientCapacityException; InternalServerError InvalidOperationException;
                InvalidRequestException; LimitExceededException; ThrottlingException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_firewall_policy_v2(x_amz_target, request_options=request_options))

    def delete_firewall_policy_v2(
        self,
        x_amz_target: XAmzTargetDeleteFirewallPolicyV2OrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified FirewallPolicyV2.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidOperationException; InvalidRequestException; ResourceNotFoundException;
                ThrottlingException; UnsupportedOperationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_firewall_policy_v2(x_amz_target, request_options=request_options))

    def describe_firewall_policy_v2(
        self,
        x_amz_target: XAmzTargetDescribeFirewallPolicyV2OrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the data objects for the specified Next Generation policy.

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
            self._with_raw_response.describe_firewall_policy_v2(x_amz_target, request_options=request_options)
        )

    def update_firewall_policy_v2(
        self,
        x_amz_target: XAmzTargetUpdateFirewallPolicyV2OrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Updates the properties of the specified Next Generation policy.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidOperationException; InvalidRequestException; InvalidTokenException;
                ResourceNotFoundException; ThrottlingException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.update_firewall_policy_v2(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> FirewallPolicyV2ApiWithRawResponse:
        return self._with_raw_response


class AsyncFirewallPolicyV2Api:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncFirewallPolicyV2ApiWithRawResponse(client, server, auth)

    async def create_firewall_policy_v2(
        self,
        x_amz_target: XAmzTargetAwsNetworkFirewallFirewallPolicyV2ApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a Next Generation policy according to the specifications. A Next Generation policy defines the
        behavior of a firewall in a collection of firewall engine and IPS engine rule groups and other settings. You can
        use one firewall policy for multiple firewalls. For more information, see Next Generation policies in the
        Network Firewall Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InsufficientCapacityException; InternalServerError InvalidOperationException;
                InvalidRequestException; LimitExceededException; ThrottlingException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.create_firewall_policy_v2(x_amz_target, request_options=request_options)
        )

    async def delete_firewall_policy_v2(
        self,
        x_amz_target: XAmzTargetDeleteFirewallPolicyV2OrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified FirewallPolicyV2.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidOperationException; InvalidRequestException; ResourceNotFoundException;
                ThrottlingException; UnsupportedOperationException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.delete_firewall_policy_v2(x_amz_target, request_options=request_options)
        )

    async def describe_firewall_policy_v2(
        self,
        x_amz_target: XAmzTargetDescribeFirewallPolicyV2OrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the data objects for the specified Next Generation policy.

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
            await self._with_raw_response.describe_firewall_policy_v2(x_amz_target, request_options=request_options)
        )

    async def update_firewall_policy_v2(
        self,
        x_amz_target: XAmzTargetUpdateFirewallPolicyV2OrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Updates the properties of the specified Next Generation policy.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidOperationException; InvalidRequestException; InvalidTokenException;
                ResourceNotFoundException; ThrottlingException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.update_firewall_policy_v2(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncFirewallPolicyV2ApiWithRawResponse:
        return self._with_raw_response


class FirewallPolicyV2ApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_firewall_policy_v2(
        self,
        x_amz_target: XAmzTargetAwsNetworkFirewallFirewallPolicyV2ApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateFirewallPolicyV2ErrorBody]:
        """Creates a Next Generation policy according to the specifications. A Next Generation policy defines the
        behavior of a firewall in a collection of firewall engine and IPS engine rule groups and other settings. You can
        use one firewall policy for multiple firewalls. For more information, see Next Generation policies in the
        Network Firewall Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateFirewallPolicyV2"),
            headers=[
                param[XAmzTargetAwsNetworkFirewallFirewallPolicyV2ApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_firewall_policy_v2_error_mapper,
            request_options=request_options,
        )

    def delete_firewall_policy_v2(
        self,
        x_amz_target: XAmzTargetDeleteFirewallPolicyV2OrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteFirewallPolicyV2ErrorBody]:
        """Deletes the specified FirewallPolicyV2.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteFirewallPolicyV2"),
            headers=[
                param[XAmzTargetDeleteFirewallPolicyV2OrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_firewall_policy_v2_error_mapper,
            request_options=request_options,
        )

    def describe_firewall_policy_v2(
        self,
        x_amz_target: XAmzTargetDescribeFirewallPolicyV2OrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeFirewallPolicyV2ErrorBody]:
        """Returns the data objects for the specified Next Generation policy.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeFirewallPolicyV2"),
            headers=[
                param[XAmzTargetDescribeFirewallPolicyV2OrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_firewall_policy_v2_error_mapper,
            request_options=request_options,
        )

    def update_firewall_policy_v2(
        self,
        x_amz_target: XAmzTargetUpdateFirewallPolicyV2OrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateFirewallPolicyV2ErrorBody]:
        """Updates the properties of the specified Next Generation policy.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateFirewallPolicyV2"),
            headers=[
                param[XAmzTargetUpdateFirewallPolicyV2OrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_firewall_policy_v2_error_mapper,
            request_options=request_options,
        )


class AsyncFirewallPolicyV2ApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_firewall_policy_v2(
        self,
        x_amz_target: XAmzTargetAwsNetworkFirewallFirewallPolicyV2ApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateFirewallPolicyV2ErrorBody]:
        """Creates a Next Generation policy according to the specifications. A Next Generation policy defines the
        behavior of a firewall in a collection of firewall engine and IPS engine rule groups and other settings. You can
        use one firewall policy for multiple firewalls. For more information, see Next Generation policies in the
        Network Firewall Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateFirewallPolicyV2"),
            headers=[
                param[XAmzTargetAwsNetworkFirewallFirewallPolicyV2ApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_firewall_policy_v2_error_mapper,
            request_options=request_options,
        )

    async def delete_firewall_policy_v2(
        self,
        x_amz_target: XAmzTargetDeleteFirewallPolicyV2OrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteFirewallPolicyV2ErrorBody]:
        """Deletes the specified FirewallPolicyV2.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteFirewallPolicyV2"),
            headers=[
                param[XAmzTargetDeleteFirewallPolicyV2OrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_firewall_policy_v2_error_mapper,
            request_options=request_options,
        )

    async def describe_firewall_policy_v2(
        self,
        x_amz_target: XAmzTargetDescribeFirewallPolicyV2OrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeFirewallPolicyV2ErrorBody]:
        """Returns the data objects for the specified Next Generation policy.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeFirewallPolicyV2"),
            headers=[
                param[XAmzTargetDescribeFirewallPolicyV2OrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_firewall_policy_v2_error_mapper,
            request_options=request_options,
        )

    async def update_firewall_policy_v2(
        self,
        x_amz_target: XAmzTargetUpdateFirewallPolicyV2OrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateFirewallPolicyV2ErrorBody]:
        """Updates the properties of the specified Next Generation policy.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateFirewallPolicyV2"),
            headers=[
                param[XAmzTargetUpdateFirewallPolicyV2OrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_firewall_policy_v2_error_mapper,
            request_options=request_options,
        )
