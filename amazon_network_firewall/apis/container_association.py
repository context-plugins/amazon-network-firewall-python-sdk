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
from ..errors.create_container_association_error import (
    CreateContainerAssociationErrorBody,
    create_container_association_error_mapper,
)
from ..errors.delete_container_association_error import (
    DeleteContainerAssociationErrorBody,
    delete_container_association_error_mapper,
)
from ..errors.describe_container_association_error import (
    DescribeContainerAssociationErrorBody,
    describe_container_association_error_mapper,
)
from ..errors.list_container_associations_error import (
    ListContainerAssociationsErrorBody,
    list_container_associations_error_mapper,
)
from ..errors.update_container_association_error import (
    UpdateContainerAssociationErrorBody,
    update_container_association_error_mapper,
)
from ..models.enums.x_amz_target_aws_network_firewall_container_association_api import (
    XAmzTargetAwsNetworkFirewallContainerAssociationApiOrStr,
)
from ..models.enums.x_amz_target_delete_container_association import XAmzTargetDeleteContainerAssociationOrStr
from ..models.enums.x_amz_target_describe_container_association import XAmzTargetDescribeContainerAssociationOrStr
from ..models.enums.x_amz_target_list_container_associations import XAmzTargetListContainerAssociationsOrStr
from ..models.enums.x_amz_target_update_container_association import XAmzTargetUpdateContainerAssociationOrStr
from ..server.server import Server


class ContainerAssociation:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ContainerAssociationWithRawResponse(client, server, auth)

    def create_container_association(
        self,
        x_amz_target: XAmzTargetAwsNetworkFirewallContainerAssociationApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a Network Firewall container association. The association monitors container lifecycle events in your
        Amazon ECS or Amazon EKS clusters and resolves running container addresses for use in firewall rules.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InsufficientCapacityException; InternalServerError InvalidRequestException;
                LimitExceededException; ThrottlingException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.create_container_association(x_amz_target, request_options=request_options)
        )

    def delete_container_association(
        self,
        x_amz_target: XAmzTargetDeleteContainerAssociationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a container association. The resource transitions to a DELETING state. Deletion is asynchronous -
        Network Firewall returns immediately while cleanup proceeds in the background. You can't delete a container
        association while a rule group references it.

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
            self._with_raw_response.delete_container_association(x_amz_target, request_options=request_options)
        )

    def describe_container_association(
        self,
        x_amz_target: XAmzTargetDescribeContainerAssociationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves the configuration and status of a container association.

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
            self._with_raw_response.describe_container_association(x_amz_target, request_options=request_options)
        )

    def list_container_associations(
        self,
        x_amz_target: XAmzTargetListContainerAssociationsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the container associations in your account and Region. Use the NextToken parameter in subsequent
        requests to retrieve additional results.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidRequestException; ThrottlingException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.list_container_associations(x_amz_target, request_options=request_options)
        )

    def update_container_association(
        self,
        x_amz_target: XAmzTargetUpdateContainerAssociationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Updates the monitoring configurations and description of a container association. You can't change the
        container type after creation. Provide an update token to enable optimistic concurrency control.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidRequestException; InvalidTokenException; LimitExceededException;
                ResourceNotFoundException; ThrottlingException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.update_container_association(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> ContainerAssociationWithRawResponse:
        return self._with_raw_response


class AsyncContainerAssociation:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncContainerAssociationWithRawResponse(client, server, auth)

    async def create_container_association(
        self,
        x_amz_target: XAmzTargetAwsNetworkFirewallContainerAssociationApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a Network Firewall container association. The association monitors container lifecycle events in your
        Amazon ECS or Amazon EKS clusters and resolves running container addresses for use in firewall rules.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InsufficientCapacityException; InternalServerError InvalidRequestException;
                LimitExceededException; ThrottlingException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.create_container_association(x_amz_target, request_options=request_options)
        )

    async def delete_container_association(
        self,
        x_amz_target: XAmzTargetDeleteContainerAssociationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a container association. The resource transitions to a DELETING state. Deletion is asynchronous -
        Network Firewall returns immediately while cleanup proceeds in the background. You can't delete a container
        association while a rule group references it.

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
            await self._with_raw_response.delete_container_association(x_amz_target, request_options=request_options)
        )

    async def describe_container_association(
        self,
        x_amz_target: XAmzTargetDescribeContainerAssociationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves the configuration and status of a container association.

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
            await self._with_raw_response.describe_container_association(x_amz_target, request_options=request_options)
        )

    async def list_container_associations(
        self,
        x_amz_target: XAmzTargetListContainerAssociationsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the container associations in your account and Region. Use the NextToken parameter in subsequent
        requests to retrieve additional results.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidRequestException; ThrottlingException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_container_associations(x_amz_target, request_options=request_options)
        )

    async def update_container_association(
        self,
        x_amz_target: XAmzTargetUpdateContainerAssociationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Updates the monitoring configurations and description of a container association. You can't change the
        container type after creation. Provide an update token to enable optimistic concurrency control.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidRequestException; InvalidTokenException; LimitExceededException;
                ResourceNotFoundException; ThrottlingException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.update_container_association(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncContainerAssociationWithRawResponse:
        return self._with_raw_response


class ContainerAssociationWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_container_association(
        self,
        x_amz_target: XAmzTargetAwsNetworkFirewallContainerAssociationApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateContainerAssociationErrorBody]:
        """Creates a Network Firewall container association. The association monitors container lifecycle events in your
        Amazon ECS or Amazon EKS clusters and resolves running container addresses for use in firewall rules.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateContainerAssociation"),
            headers=[
                param[XAmzTargetAwsNetworkFirewallContainerAssociationApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_container_association_error_mapper,
            request_options=request_options,
        )

    def delete_container_association(
        self,
        x_amz_target: XAmzTargetDeleteContainerAssociationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteContainerAssociationErrorBody]:
        """Deletes a container association. The resource transitions to a DELETING state. Deletion is asynchronous -
        Network Firewall returns immediately while cleanup proceeds in the background. You can't delete a container
        association while a rule group references it.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteContainerAssociation"),
            headers=[
                param[XAmzTargetDeleteContainerAssociationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_container_association_error_mapper,
            request_options=request_options,
        )

    def describe_container_association(
        self,
        x_amz_target: XAmzTargetDescribeContainerAssociationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeContainerAssociationErrorBody]:
        """Retrieves the configuration and status of a container association.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeContainerAssociation"),
            headers=[
                param[XAmzTargetDescribeContainerAssociationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_container_association_error_mapper,
            request_options=request_options,
        )

    def list_container_associations(
        self,
        x_amz_target: XAmzTargetListContainerAssociationsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListContainerAssociationsErrorBody]:
        """Lists the container associations in your account and Region. Use the NextToken parameter in subsequent
        requests to retrieve additional results.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListContainerAssociations"),
            headers=[
                param[XAmzTargetListContainerAssociationsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_container_associations_error_mapper,
            request_options=request_options,
        )

    def update_container_association(
        self,
        x_amz_target: XAmzTargetUpdateContainerAssociationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateContainerAssociationErrorBody]:
        """Updates the monitoring configurations and description of a container association. You can't change the
        container type after creation. Provide an update token to enable optimistic concurrency control.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateContainerAssociation"),
            headers=[
                param[XAmzTargetUpdateContainerAssociationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_container_association_error_mapper,
            request_options=request_options,
        )


class AsyncContainerAssociationWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_container_association(
        self,
        x_amz_target: XAmzTargetAwsNetworkFirewallContainerAssociationApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateContainerAssociationErrorBody]:
        """Creates a Network Firewall container association. The association monitors container lifecycle events in your
        Amazon ECS or Amazon EKS clusters and resolves running container addresses for use in firewall rules.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateContainerAssociation"),
            headers=[
                param[XAmzTargetAwsNetworkFirewallContainerAssociationApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_container_association_error_mapper,
            request_options=request_options,
        )

    async def delete_container_association(
        self,
        x_amz_target: XAmzTargetDeleteContainerAssociationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteContainerAssociationErrorBody]:
        """Deletes a container association. The resource transitions to a DELETING state. Deletion is asynchronous -
        Network Firewall returns immediately while cleanup proceeds in the background. You can't delete a container
        association while a rule group references it.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteContainerAssociation"),
            headers=[
                param[XAmzTargetDeleteContainerAssociationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_container_association_error_mapper,
            request_options=request_options,
        )

    async def describe_container_association(
        self,
        x_amz_target: XAmzTargetDescribeContainerAssociationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeContainerAssociationErrorBody]:
        """Retrieves the configuration and status of a container association.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeContainerAssociation"),
            headers=[
                param[XAmzTargetDescribeContainerAssociationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_container_association_error_mapper,
            request_options=request_options,
        )

    async def list_container_associations(
        self,
        x_amz_target: XAmzTargetListContainerAssociationsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListContainerAssociationsErrorBody]:
        """Lists the container associations in your account and Region. Use the NextToken parameter in subsequent
        requests to retrieve additional results.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListContainerAssociations"),
            headers=[
                param[XAmzTargetListContainerAssociationsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_container_associations_error_mapper,
            request_options=request_options,
        )

    async def update_container_association(
        self,
        x_amz_target: XAmzTargetUpdateContainerAssociationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateContainerAssociationErrorBody]:
        """Updates the monitoring configurations and description of a container association. You can't change the
        container type after creation. Provide an update token to enable optimistic concurrency control.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateContainerAssociation"),
            headers=[
                param[XAmzTargetUpdateContainerAssociationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_container_association_error_mapper,
            request_options=request_options,
        )
