from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ContainerAttribute(SdkBaseModel):
    key: str = Field(alias="Key")
    """The attribute key to filter on. For Amazon EKS, specify namespace to filter by namespace, or specify a Kubernetes
    label key. For Amazon ECS, specify a container instance attribute name. Keys don't support wildcards. Valid
    characters are letters, numbers, spaces, hyphens (-), underscores (_), periods (.), forward slashes (/), and colons
    (:)."""

    value: str = Field(alias="Value")
    r"""The attribute value to match. You can specify an exact value, such as payments-api, or a wildcard pattern, such
    as payments-*. Valid characters are letters, numbers, spaces, hyphens (-), underscores (_), periods (.), forward
    slashes (/), colons (:), asterisks (*), and backslashes (\). Network Firewall evaluates the value using the
    following rules: An asterisk (*) matches zero or more characters. For example, payments-* matches payments-,
    payments-api, and payments-api-v2, and *-prod matches web-prod. The pattern must match the entire value. For
    example, payments-* doesn't match my-payments-api"""


class ContainerAttributeDict(TypedDict):
    key: str
    value: str
