from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.tls_intercept_mode import TlsInterceptModeOrStr


class TlsInterceptPropertiesRequest(SdkBaseModel):
    pca_arn: Optional[str] = Field(default=UNSET, alias="PcaArn")
    """Private Certificate Authority (PCA) used to issue private TLS certificates so that the proxy can present
    PCA-signed certificates which applications trust through the same root, establishing a secure and consistent trust
    model for encrypted communication."""

    tls_intercept_mode: Optional[TlsInterceptModeOrStr] = Field(default=UNSET, alias="TlsInterceptMode")
    """Specifies whether to enable or disable TLS Intercept Mode."""


class TlsInterceptPropertiesRequestDict(TypedDict):
    pca_arn: NotRequired[str]
    tls_intercept_mode: NotRequired[TlsInterceptModeOrStr]
