from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .action_definition import ActionDefinition, ActionDefinitionDict


class CustomAction(SdkBaseModel):
    action_name: str = Field(alias="ActionName")
    """The descriptive name of the custom action. You can't change the name of a custom action after you create it."""

    action_definition: ActionDefinition = Field(alias="ActionDefinition")


class CustomActionDict(TypedDict):
    action_name: str
    action_definition: ActionDefinitionDict
