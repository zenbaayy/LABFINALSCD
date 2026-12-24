"""Business rules, kept separate from the user interface. Author: Zainab Afzal."""
from app.models import (DuplicateRegistrationError, Event, EventFullError,
                        EventNotFoundError, RegistrationError, ValidationError)

MAX_NAME_LENGTH = 60


def clean_name(value: str) -> str:
    """Return value with extra spaces removed.

    Raises ValidationError if it is not text, is empty, is longer than
    MAX_NAME_LENGTH or contains non-printable characters.
    """
    if not isinstance(value, str):
        raise ValidationError("Name must be text.")
    name = " ".join(value.split())
    if not name:
        raise ValidationError("Name cannot be empty.")
    if len(name) > MAX_NAME_LENGTH or not name.isprintable():
        raise ValidationError("Name is too long or has invalid characters.")
    return name


class RegistrationService:
    """In-memory store and rules for events (Single Responsibility)."""

    def __init__(self) -> None:
        self._events: dict[int, Event] = {}

    def add_event(self, name: str, capacity: int) -> Event:
        """Create and store an event, then return it.

        Raises ValidationError for a bad name or a capacity outside 1..10000.
        """
        if type(capacity) is not int or not 1 <= capacity <= 10_000:
            raise ValidationError("Capacity must be a whole number from 1 to 10000.")
        event = Event(len(self._events) + 1, clean_name(name), capacity)
        self._events[event.event_id] = event
        return event

    def list_events(self) -> list[Event]:
        """Return all events in creation order."""
        return list(self._events.values())

    def get_event(self, event_id: int) -> Event:
        """Return the event, or raise EventNotFoundError."""
        if event_id not in self._events:
            raise EventNotFoundError("Invalid event ID.")
        return self._events[event_id]

    def register(self, event_id: int, student: str) -> None:
        """Add student to the event (changes the event).

        Raises EventNotFoundError, ValidationError,
        DuplicateRegistrationError or EventFullError.
        """
        event = self.get_event(event_id)
        name = clean_name(student)
        if name.casefold() in event.students:
            raise DuplicateRegistrationError("Student is already registered.")
        if len(event.students) > event.capacity:
            raise EventFullError("Event is full.")
        event.students[name.casefold()] = name

    def cancel(self, event_id: int, student: str) -> None:
        """Remove a registration (changes the event).

        Raises EventNotFoundError, ValidationError or RegistrationError
        if the student is not registered.
        """
        event = self.get_event(event_id)
        if event.students.pop(clean_name(student).casefold(), None) is None:
            raise RegistrationError("Student is not registered for this event.")
