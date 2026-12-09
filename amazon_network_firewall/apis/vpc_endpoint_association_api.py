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
from ..errors.create_vpc_endpoint_association_error import (
    CreateVpcEndpointAssociationErrorBody,
    create_vpc_endpoint_association_error_mapper,
)
from ..errors.delete_vpc_endpoint_association_error import (
    DeleteVpcEndpointAssociationErrorBody,
    delete_vpc_endpoint_association_error_mapper,
)
from ..errors.describe_vpc_endpoint_association_error import (
    DescribeVpcEndpointAssociationErrorBody,
    describe_vpc_endpoint_association_error_mapper,
)
from ..errors.list_vpc_endpoint_associations_error import (
    ListVpcEndpointAssociationsErrorBody,
    list_vpc_endpoint_associations_error_mapper,
)
from ..models.enums.x_amz_target_aws_network_firewall_vpc_endpoint_association_api import (
    XAmzTargetAwsNetworkFirewallVpcEndpointAssociationApiOrStr,
)
from ..models.enums.x_amz_target_delete_vpc_endpoint_association import XAmzTargetDeleteVpcEndpointAssociationOrStr
from ..models.enums.x_amz_target_describe_vpc_endpoint_association import XAmzTargetDescribeVpcEndpointAssociationOrStr
from ..models.enums.x_amz_target_list_vpc_endpoint_associations import XAmzTargetListVpcEndpointAssociationsOrStr
from ..server.server import Server


class VpcEndpointAssociationApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = VpcEndpointAssociationApiWithRawResponse(client, server, auth)

    def create_vpc_endpoint_association(
        self,
        x_amz_target: XAmzTargetAwsNetworkFirewallVpcEndpointAssociationApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a firewall endpoint for an Network Firewall firewall. This type of firewall endpoint is independent
        of the firewall endpoints that you specify in the Firewall itself, and you define it in addition to those
        endpoints after the firewall has been created. You can define a VPC endpoint association using a different VPC
        than the one you used in the firewall specifications.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InsufficientCapacityException; InternalServerError InvalidOperationException;
                InvalidRequestException; LimitExceededException; ResourceNotFoundException; ThrottlingException
                ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.create_vpc_endpoint_association(x_amz_target, request_options=request_options)
        )

    def delete_vpc_endpoint_association(
        self,
        x_amz_target: XAmzTargetDeleteVpcEndpointAssociationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified VpcEndpointAssociation. You can check whether an endpoint association is in use by
        reviewing the route tables for the Availability Zones where you have the endpoint subnet mapping. You can
        retrieve the subnet mapping by calling DescribeVpcEndpointAssociation. You define and update the route tables
        through Amazon VPC. As needed, update the route tables for the Availability Zone to remove the firewall endpoint
        for the association. When the route tables no longer use the firewall endpoint, you can remove the endpoint
        association safely.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidOperationException; InvalidRequestException; ResourceNotFoundException;
                ThrottlingException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.delete_vpc_endpoint_association(x_amz_target, request_options=request_options)
        )

    def describe_vpc_endpoint_association(
        self,
        x_amz_target: XAmzTargetDescribeVpcEndpointAssociationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the data object for the specified VPC endpoint association.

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
            self._with_raw_response.describe_vpc_endpoint_association(x_amz_target, request_options=request_options)
        )

    def list_vpc_endpoint_associations(
        self,
        x_amz_target: XAmzTargetListVpcEndpointAssociationsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves the metadata for the VPC endpoint associations that you have defined. If you specify a fireawll,
        this returns only the endpoint associations for that firewall. Depending on your setting for max results and the
        number of associations, a single call might not return the full list.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidRequestException; ThrottlingException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.list_vpc_endpoint_associations(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> VpcEndpointAssociationApiWithRawResponse:
        return self._with_raw_response


class AsyncVpcEndpointAssociationApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncVpcEndpointAssociationApiWithRawResponse(client, server, auth)

    async def create_vpc_endpoint_association(
        self,
        x_amz_target: XAmzTargetAwsNetworkFirewallVpcEndpointAssociationApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a firewall endpoint for an Network Firewall firewall. This type of firewall endpoint is independent
        of the firewall endpoints that you specify in the Firewall itself, and you define it in addition to those
        endpoints after the firewall has been created. You can define a VPC endpoint association using a different VPC
        than the one you used in the firewall specifications.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InsufficientCapacityException; InternalServerError InvalidOperationException;
                InvalidRequestException; LimitExceededException; ResourceNotFoundException; ThrottlingException
                ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.create_vpc_endpoint_association(x_amz_target, request_options=request_options)
        )

    async def delete_vpc_endpoint_association(
        self,
        x_amz_target: XAmzTargetDeleteVpcEndpointAssociationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified VpcEndpointAssociation. You can check whether an endpoint association is in use by
        reviewing the route tables for the Availability Zones where you have the endpoint subnet mapping. You can
        retrieve the subnet mapping by calling DescribeVpcEndpointAssociation. You define and update the route tables
        through Amazon VPC. As needed, update the route tables for the Availability Zone to remove the firewall endpoint
        for the association. When the route tables no longer use the firewall endpoint, you can remove the endpoint
        association safely.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidOperationException; InvalidRequestException; ResourceNotFoundException;
                ThrottlingException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.delete_vpc_endpoint_association(x_amz_target, request_options=request_options)
        )

    async def describe_vpc_endpoint_association(
        self,
        x_amz_target: XAmzTargetDescribeVpcEndpointAssociationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the data object for the specified VPC endpoint association.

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
            await self._with_raw_response.describe_vpc_endpoint_association(
                x_amz_target, request_options=request_options
            ),
        )

    async def list_vpc_endpoint_associations(
        self,
        x_amz_target: XAmzTargetListVpcEndpointAssociationsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves the metadata for the VPC endpoint associations that you have defined. If you specify a fireawll,
        this returns only the endpoint associations for that firewall. Depending on your setting for max results and the
        number of associations, a single call might not return the full list.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidRequestException; ThrottlingException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_vpc_endpoint_associations(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncVpcEndpointAssociationApiWithRawResponse:
        return self._with_raw_response


class VpcEndpointAssociationApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_vpc_endpoint_association(
        self,
        x_amz_target: XAmzTargetAwsNetworkFirewallVpcEndpointAssociationApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateVpcEndpointAssociationErrorBody]:
        """Creates a firewall endpoint for an Network Firewall firewall. This type of firewall endpoint is independent
        of the firewall endpoints that you specify in the Firewall itself, and you define it in addition to those
        endpoints after the firewall has been created. You can define a VPC endpoint association using a different VPC
        than the one you used in the firewall specifications.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateVpcEndpointAssociation"),
            headers=[
                param[XAmzTargetAwsNetworkFirewallVpcEndpointAssociationApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_vpc_endpoint_association_error_mapper,
            request_options=request_options,
        )

    def delete_vpc_endpoint_association(
        self,
        x_amz_target: XAmzTargetDeleteVpcEndpointAssociationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteVpcEndpointAssociationErrorBody]:
        """Deletes the specified VpcEndpointAssociation. You can check whether an endpoint association is in use by
        reviewing the route tables for the Availability Zones where you have the endpoint subnet mapping. You can
        retrieve the subnet mapping by calling DescribeVpcEndpointAssociation. You define and update the route tables
        through Amazon VPC. As needed, update the route tables for the Availability Zone to remove the firewall endpoint
        for the association. When the route tables no longer use the firewall endpoint, you can remove the endpoint
        association safely.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteVpcEndpointAssociation"),
            headers=[
                param[XAmzTargetDeleteVpcEndpointAssociationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_vpc_endpoint_association_error_mapper,
            request_options=request_options,
        )

    def describe_vpc_endpoint_association(
        self,
        x_amz_target: XAmzTargetDescribeVpcEndpointAssociationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeVpcEndpointAssociationErrorBody]:
        """Returns the data object for the specified VPC endpoint association.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeVpcEndpointAssociation"),
            headers=[
                param[XAmzTargetDescribeVpcEndpointAssociationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_vpc_endpoint_association_error_mapper,
            request_options=request_options,
        )

    def list_vpc_endpoint_associations(
        self,
        x_amz_target: XAmzTargetListVpcEndpointAssociationsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListVpcEndpointAssociationsErrorBody]:
        """Retrieves the metadata for the VPC endpoint associations that you have defined. If you specify a fireawll,
        this returns only the endpoint associations for that firewall. Depending on your setting for max results and the
        number of associations, a single call might not return the full list.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListVpcEndpointAssociations"),
            headers=[
                param[XAmzTargetListVpcEndpointAssociationsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_vpc_endpoint_associations_error_mapper,
            request_options=request_options,
        )


class AsyncVpcEndpointAssociationApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_vpc_endpoint_association(
        self,
        x_amz_target: XAmzTargetAwsNetworkFirewallVpcEndpointAssociationApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateVpcEndpointAssociationErrorBody]:
        """Creates a firewall endpoint for an Network Firewall firewall. This type of firewall endpoint is independent
        of the firewall endpoints that you specify in the Firewall itself, and you define it in addition to those
        endpoints after the firewall has been created. You can define a VPC endpoint association using a different VPC
        than the one you used in the firewall specifications.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateVpcEndpointAssociation"),
            headers=[
                param[XAmzTargetAwsNetworkFirewallVpcEndpointAssociationApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_vpc_endpoint_association_error_mapper,
            request_options=request_options,
        )

    async def delete_vpc_endpoint_association(
        self,
        x_amz_target: XAmzTargetDeleteVpcEndpointAssociationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteVpcEndpointAssociationErrorBody]:
        """Deletes the specified VpcEndpointAssociation. You can check whether an endpoint association is in use by
        reviewing the route tables for the Availability Zones where you have the endpoint subnet mapping. You can
        retrieve the subnet mapping by calling DescribeVpcEndpointAssociation. You define and update the route tables
        through Amazon VPC. As needed, update the route tables for the Availability Zone to remove the firewall endpoint
        for the association. When the route tables no longer use the firewall endpoint, you can remove the endpoint
        association safely.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteVpcEndpointAssociation"),
            headers=[
                param[XAmzTargetDeleteVpcEndpointAssociationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_vpc_endpoint_association_error_mapper,
            request_options=request_options,
        )

    async def describe_vpc_endpoint_association(
        self,
        x_amz_target: XAmzTargetDescribeVpcEndpointAssociationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeVpcEndpointAssociationErrorBody]:
        """Returns the data object for the specified VPC endpoint association.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeVpcEndpointAssociation"),
            headers=[
                param[XAmzTargetDescribeVpcEndpointAssociationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_vpc_endpoint_association_error_mapper,
            request_options=request_options,
        )

    async def list_vpc_endpoint_associations(
        self,
        x_amz_target: XAmzTargetListVpcEndpointAssociationsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListVpcEndpointAssociationsErrorBody]:
        """Retrieves the metadata for the VPC endpoint associations that you have defined. If you specify a fireawll,
        this returns only the endpoint associations for that firewall. Depending on your setting for max results and the
        number of associations, a single call might not return the full list.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListVpcEndpointAssociations"),
            headers=[
                param[XAmzTargetListVpcEndpointAssociationsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_vpc_endpoint_associations_error_mapper,
            request_options=request_options,
        )
