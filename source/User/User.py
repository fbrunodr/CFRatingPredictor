from enum import Enum

from source.Event.Event import Event, RatingUpdateEvent


class Region(Enum):
    SUPER_NERDS = "SUPER_NERDS"  # China, Japan, USA, ...
    INDIA = "INDIA"
    BRATINA = "BRATINA"  # Brazil, Argentina
    CANADA = "CANADA"
    AUSTRAZEALAND = "AUSTRAZEALAND"  # Australia, New Zealand
    WESTERN_EUROPE = "WESTERN_EUROPE"
    EASTERN_EUROPE = "EASTERN_EUROPE"
    MIDDLE_EAST = "MIDDLE_EAST"
    PERSIAN = "PERSIAN"
    NORTH_AFRICA = "NORTH_AFRICA"
    SOUTH_AFRICA = "SOUTH_AFRICA"
    SOUTHEAST_ASIA = "SOUTHEAST_ASIA"
    LATAM = "LATAM"
    OTHER_OR_UNKNOWN = "OTHER_OR_UNKNOWN"


class User:
    def __init__(
        self,
        handle: str,
        account_creation_time: int,
        region: Region,
    ):
        self.handle = handle
        self.account_creation_time = account_creation_time
        self.region = region
        self.events = []
        self.are_events_sorted = True

    def add_event(self, event: Event):
        self.events.append(event)
        self.are_events_sorted = False

    def _order_events(self):
        if not self.are_events_sorted:
            self.events.sort(key=lambda x: x.timestamp)
            self.are_events_sorted = True

    def get_events(self, timestampCutoff: int) -> list[Event]:
        self._order_events()
        for i in range(len(self.events)):
            if self.events[i].timestamp > timestampCutoff:
                return self.events[:i]

        return self.events

    def get_rating_at_time(self, timestampCutoff: int) -> int:
        self._order_events()
        rating = 0
        for event in self.events:
            if event.timestamp > timestampCutoff:
                break
            if isinstance(event, RatingUpdateEvent):
                rating = event.new_rating
        return rating

    def get_max_rating_at_time(self, timestampCutoff: int) -> int:
        self._order_events()
        max_rating = 0
        for event in self.events:
            if event.timestamp > timestampCutoff:
                break
            if isinstance(event, RatingUpdateEvent):
                max_rating = max(max_rating, event.new_rating)
        return max_rating
