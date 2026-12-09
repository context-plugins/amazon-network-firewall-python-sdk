from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type_listener_property import TypeListenerPropertyOrStr


class ListenerProperty(SdkBaseModel):
    port: Optional[int] = Field(default=UNSET, alias="Port")
    """Port for processing traffic."""

    type_: Optional[TypeListenerPropertyOrStr] = Field(default=UNSET, alias="Type")
    """Selection of HTTP or HTTPS traffic."""


class ListenerPropertyDict(TypedDict):
    port: NotRequired[int]
    type_: NotRequired[TypeListenerPropertyOrStr]
