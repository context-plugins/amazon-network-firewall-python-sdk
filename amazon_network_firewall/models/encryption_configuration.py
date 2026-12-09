from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type import TypeOrStr


class EncryptionConfiguration(SdkBaseModel):
    key_id: Optional[str] = Field(default=UNSET, alias="KeyId")
    """The ID of the Amazon Web Services Key Management Service (KMS) customer managed key. You can use any of the key
    identifiers that KMS supports, unless you're using a key that's managed by another account. If you're using a key
    managed by another account, then specify the key ARN. For more information, see Key ID in the Amazon Web Services
    KMS Developer Guide."""

    type_: TypeOrStr = Field(alias="Type")
    """The type of Amazon Web Services KMS key to use for encryption of your Network Firewall resources."""


class EncryptionConfigurationDict(TypedDict):
    key_id: NotRequired[str]
    type_: TypeOrStr
