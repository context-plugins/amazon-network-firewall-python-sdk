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
from ..errors.accept_network_firewall_transit_gateway_attachment_error import (
    AcceptNetworkFirewallTransitGatewayAttachmentErrorBody,
    accept_network_firewall_transit_gateway_attachment_error_mapper,
)
from ..errors.delete_network_firewall_transit_gateway_attachment_error import (
    DeleteNetworkFirewallTransitGatewayAttachmentErrorBody,
    delete_network_firewall_transit_gateway_attachment_error_mapper,
)
from ..errors.reject_network_firewall_transit_gateway_attachment_error import (
    RejectNetworkFirewallTransitGatewayAttachmentErrorBody,
    reject_network_firewall_transit_gateway_attachment_error_mapper,
)
from ..models.enums.x_amz_target_aws_network_firewall_network_firewall_transit_gateway_attachment_api import (
    XAmzTargetAwsNetworkFirewallNetworkFirewallTransitGatewayAttachmentApiOrStr,
)
from ..models.enums.x_amz_target_delete_network_firewall_transit_gateway_attachment import (
    XAmzTargetDeleteNetworkFirewallTransitGatewayAttachmentOrStr,
)
from ..models.enums.x_amz_target_reject_network_firewall_transit_gateway_attachment import (
    XAmzTargetRejectNetworkFirewallTransitGatewayAttachmentOrStr,
)
from ..server.server import Server


class NetworkFirewallTransitGatewayAttachment:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = NetworkFirewallTransitGatewayAttachmentWithRawResponse(client, server, auth)

    def accept_network_firewall_transit_gateway_attachment(
        self,
        x_amz_target: XAmzTargetAwsNetworkFirewallNetworkFirewallTransitGatewayAttachmentApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Accepts a transit gateway attachment request for Network Firewall. When you accept the attachment request,
        Network Firewall creates the necessary routing components to enable traffic flow between the transit gateway and
        firewall endpoints. You must accept a transit gateway attachment to complete the creation of a transit
        gateway-attached firewall, unless auto-accept is enabled on the transit gateway. After acceptance, use
        DescribeFirewall to verify the firewall status. To reject an attachment instead of accepting it, use
        RejectNetworkFirewallTransitGatewayAttachment. It can take several minutes for the attachment acceptance to
        complete and the firewall to become available.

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
            self._with_raw_response.accept_network_firewall_transit_gateway_attachment(
                x_amz_target, request_options=request_options
            ),
        )

    def delete_network_firewall_transit_gateway_attachment(
        self,
        x_amz_target: XAmzTargetDeleteNetworkFirewallTransitGatewayAttachmentOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a transit gateway attachment from a Network Firewall. Either the firewall owner or the transit
        gateway owner can delete the attachment. After you delete a transit gateway attachment, traffic will no longer
        flow through the firewall endpoints. After you initiate the delete operation, use DescribeFirewall to monitor
        the deletion status.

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
            self._with_raw_response.delete_network_firewall_transit_gateway_attachment(
                x_amz_target, request_options=request_options
            ),
        )

    def reject_network_firewall_transit_gateway_attachment(
        self,
        x_amz_target: XAmzTargetRejectNetworkFirewallTransitGatewayAttachmentOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Rejects a transit gateway attachment request for Network Firewall. When you reject the attachment request,
        Network Firewall cancels the creation of routing components between the transit gateway and firewall endpoints.
        Only the transit gateway owner can reject the attachment. After rejection, no traffic will flow through the
        firewall endpoints for this attachment. Use DescribeFirewall to monitor the rejection status. To accept the
        attachment instead of rejecting it, use AcceptNetworkFirewallTransitGatewayAttachment. Once rejected, you cannot
        reverse this action. To establish connectivity, you must create a new transit gateway-attached firewall.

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
            self._with_raw_response.reject_network_firewall_transit_gateway_attachment(
                x_amz_target, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> NetworkFirewallTransitGatewayAttachmentWithRawResponse:
        return self._with_raw_response


class AsyncNetworkFirewallTransitGatewayAttachment:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncNetworkFirewallTransitGatewayAttachmentWithRawResponse(client, server, auth)

    async def accept_network_firewall_transit_gateway_attachment(
        self,
        x_amz_target: XAmzTargetAwsNetworkFirewallNetworkFirewallTransitGatewayAttachmentApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Accepts a transit gateway attachment request for Network Firewall. When you accept the attachment request,
        Network Firewall creates the necessary routing components to enable traffic flow between the transit gateway and
        firewall endpoints. You must accept a transit gateway attachment to complete the creation of a transit
        gateway-attached firewall, unless auto-accept is enabled on the transit gateway. After acceptance, use
        DescribeFirewall to verify the firewall status. To reject an attachment instead of accepting it, use
        RejectNetworkFirewallTransitGatewayAttachment. It can take several minutes for the attachment acceptance to
        complete and the firewall to become available.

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
            await self._with_raw_response.accept_network_firewall_transit_gateway_attachment(
                x_amz_target, request_options=request_options
            ),
        )

    async def delete_network_firewall_transit_gateway_attachment(
        self,
        x_amz_target: XAmzTargetDeleteNetworkFirewallTransitGatewayAttachmentOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a transit gateway attachment from a Network Firewall. Either the firewall owner or the transit
        gateway owner can delete the attachment. After you delete a transit gateway attachment, traffic will no longer
        flow through the firewall endpoints. After you initiate the delete operation, use DescribeFirewall to monitor
        the deletion status.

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
            await self._with_raw_response.delete_network_firewall_transit_gateway_attachment(
                x_amz_target, request_options=request_options
            ),
        )

    async def reject_network_firewall_transit_gateway_attachment(
        self,
        x_amz_target: XAmzTargetRejectNetworkFirewallTransitGatewayAttachmentOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Rejects a transit gateway attachment request for Network Firewall. When you reject the attachment request,
        Network Firewall cancels the creation of routing components between the transit gateway and firewall endpoints.
        Only the transit gateway owner can reject the attachment. After rejection, no traffic will flow through the
        firewall endpoints for this attachment. Use DescribeFirewall to monitor the rejection status. To accept the
        attachment instead of rejecting it, use AcceptNetworkFirewallTransitGatewayAttachment. Once rejected, you cannot
        reverse this action. To establish connectivity, you must create a new transit gateway-attached firewall.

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
            await self._with_raw_response.reject_network_firewall_transit_gateway_attachment(
                x_amz_target, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncNetworkFirewallTransitGatewayAttachmentWithRawResponse:
        return self._with_raw_response


class NetworkFirewallTransitGatewayAttachmentWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def accept_network_firewall_transit_gateway_attachment(
        self,
        x_amz_target: XAmzTargetAwsNetworkFirewallNetworkFirewallTransitGatewayAttachmentApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AcceptNetworkFirewallTransitGatewayAttachmentErrorBody]:
        """Accepts a transit gateway attachment request for Network Firewall. When you accept the attachment request,
        Network Firewall creates the necessary routing components to enable traffic flow between the transit gateway and
        firewall endpoints. You must accept a transit gateway attachment to complete the creation of a transit
        gateway-attached firewall, unless auto-accept is enabled on the transit gateway. After acceptance, use
        DescribeFirewall to verify the firewall status. To reject an attachment instead of accepting it, use
        RejectNetworkFirewallTransitGatewayAttachment. It can take several minutes for the attachment acceptance to
        complete and the firewall to become available.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#AcceptNetworkFirewallTransitGatewayAttachment"),
            headers=[
                param[XAmzTargetAwsNetworkFirewallNetworkFirewallTransitGatewayAttachmentApiOrStr](
                    "X-Amz-Target", x_amz_target
                ),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=accept_network_firewall_transit_gateway_attachment_error_mapper,
            request_options=request_options,
        )

    def delete_network_firewall_transit_gateway_attachment(
        self,
        x_amz_target: XAmzTargetDeleteNetworkFirewallTransitGatewayAttachmentOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteNetworkFirewallTransitGatewayAttachmentErrorBody]:
        """Deletes a transit gateway attachment from a Network Firewall. Either the firewall owner or the transit
        gateway owner can delete the attachment. After you delete a transit gateway attachment, traffic will no longer
        flow through the firewall endpoints. After you initiate the delete operation, use DescribeFirewall to monitor
        the deletion status.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteNetworkFirewallTransitGatewayAttachment"),
            headers=[
                param[XAmzTargetDeleteNetworkFirewallTransitGatewayAttachmentOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_network_firewall_transit_gateway_attachment_error_mapper,
            request_options=request_options,
        )

    def reject_network_firewall_transit_gateway_attachment(
        self,
        x_amz_target: XAmzTargetRejectNetworkFirewallTransitGatewayAttachmentOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RejectNetworkFirewallTransitGatewayAttachmentErrorBody]:
        """Rejects a transit gateway attachment request for Network Firewall. When you reject the attachment request,
        Network Firewall cancels the creation of routing components between the transit gateway and firewall endpoints.
        Only the transit gateway owner can reject the attachment. After rejection, no traffic will flow through the
        firewall endpoints for this attachment. Use DescribeFirewall to monitor the rejection status. To accept the
        attachment instead of rejecting it, use AcceptNetworkFirewallTransitGatewayAttachment. Once rejected, you cannot
        reverse this action. To establish connectivity, you must create a new transit gateway-attached firewall.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#RejectNetworkFirewallTransitGatewayAttachment"),
            headers=[
                param[XAmzTargetRejectNetworkFirewallTransitGatewayAttachmentOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=reject_network_firewall_transit_gateway_attachment_error_mapper,
            request_options=request_options,
        )


class AsyncNetworkFirewallTransitGatewayAttachmentWithRawResponse(
    SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]
):
    async def accept_network_firewall_transit_gateway_attachment(
        self,
        x_amz_target: XAmzTargetAwsNetworkFirewallNetworkFirewallTransitGatewayAttachmentApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AcceptNetworkFirewallTransitGatewayAttachmentErrorBody]:
        """Accepts a transit gateway attachment request for Network Firewall. When you accept the attachment request,
        Network Firewall creates the necessary routing components to enable traffic flow between the transit gateway and
        firewall endpoints. You must accept a transit gateway attachment to complete the creation of a transit
        gateway-attached firewall, unless auto-accept is enabled on the transit gateway. After acceptance, use
        DescribeFirewall to verify the firewall status. To reject an attachment instead of accepting it, use
        RejectNetworkFirewallTransitGatewayAttachment. It can take several minutes for the attachment acceptance to
        complete and the firewall to become available.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#AcceptNetworkFirewallTransitGatewayAttachment"),
            headers=[
                param[XAmzTargetAwsNetworkFirewallNetworkFirewallTransitGatewayAttachmentApiOrStr](
                    "X-Amz-Target", x_amz_target
                ),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=accept_network_firewall_transit_gateway_attachment_error_mapper,
            request_options=request_options,
        )

    async def delete_network_firewall_transit_gateway_attachment(
        self,
        x_amz_target: XAmzTargetDeleteNetworkFirewallTransitGatewayAttachmentOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteNetworkFirewallTransitGatewayAttachmentErrorBody]:
        """Deletes a transit gateway attachment from a Network Firewall. Either the firewall owner or the transit
        gateway owner can delete the attachment. After you delete a transit gateway attachment, traffic will no longer
        flow through the firewall endpoints. After you initiate the delete operation, use DescribeFirewall to monitor
        the deletion status.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteNetworkFirewallTransitGatewayAttachment"),
            headers=[
                param[XAmzTargetDeleteNetworkFirewallTransitGatewayAttachmentOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_network_firewall_transit_gateway_attachment_error_mapper,
            request_options=request_options,
        )

    async def reject_network_firewall_transit_gateway_attachment(
        self,
        x_amz_target: XAmzTargetRejectNetworkFirewallTransitGatewayAttachmentOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RejectNetworkFirewallTransitGatewayAttachmentErrorBody]:
        """Rejects a transit gateway attachment request for Network Firewall. When you reject the attachment request,
        Network Firewall cancels the creation of routing components between the transit gateway and firewall endpoints.
        Only the transit gateway owner can reject the attachment. After rejection, no traffic will flow through the
        firewall endpoints for this attachment. Use DescribeFirewall to monitor the rejection status. To accept the
        attachment instead of rejecting it, use AcceptNetworkFirewallTransitGatewayAttachment. Once rejected, you cannot
        reverse this action. To establish connectivity, you must create a new transit gateway-attached firewall.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#RejectNetworkFirewallTransitGatewayAttachment"),
            headers=[
                param[XAmzTargetRejectNetworkFirewallTransitGatewayAttachmentOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=reject_network_firewall_transit_gateway_attachment_error_mapper,
            request_options=request_options,
        )
