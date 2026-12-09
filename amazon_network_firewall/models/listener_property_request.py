from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.type_listener_property import TypeListenerPropertyOrStr


class ListenerPropertyRequest(SdkBaseModel):
    port: int = Field(alias="Port")
    """Port for processing traffic."""

    type_: TypeListenerPropertyOrStr = Field(alias="Type")
    """Selection of HTTP or HTTPS traffic."""


class ListenerPropertyRequestDict(TypedDict):
    port: int
    type_: TypeListenerPropertyOrStr
