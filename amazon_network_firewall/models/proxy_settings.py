from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .listener_property import ListenerProperty, ListenerPropertyDict


class ProxySettings(SdkBaseModel):
    listener_properties: list[ListenerProperty] = Field(alias="ListenerProperties")
    """Listener properties for HTTP and HTTPS traffic."""


class ProxySettingsDict(TypedDict):
    listener_properties: list[ListenerPropertyDict]
