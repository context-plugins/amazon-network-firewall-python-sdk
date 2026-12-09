from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SubscriptionStatus(str, Enum):
    """Filters the results to show only rule groups with the specified subscription status. Use this to find subscribed
    or unsubscribed rule groups."""

    NOT_SUBSCRIBED = "NOT_SUBSCRIBED"
    SUBSCRIBED = "SUBSCRIBED"

    __str__ = str.__str__


SubscriptionStatusOrStr: TypeAlias = Annotated[SubscriptionStatus | str, open_enum_validator(SubscriptionStatus)]
