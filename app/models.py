"""Domain model and errors for Campus Event Registration. Author: Zainab Afzal."""
from dataclasses import dataclass, field


class RegistrationError(Exception):
    """Base class for all expected (user-facing) errors."""


class ValidationError(RegistrationError):
    """Input is empty, badly formed or out of range."""


class EventNotFoundError(RegistrationError):
    """No event exists with the given ID."""


class DuplicateRegistrationError(RegistrationError):
    """The student is already registered for the event."""


class EventFullError(RegistrationError):
    """The event has reached its capacity."""


@dataclass
class Event:
    """A campus event; students maps a lower-cased name to the display name."""

    event_id: int
    name: str
    capacity: int
    students: dict[str, str] = field(default_factory=dict)

    @property
    def seats_left(self) -> int:
        """Return the number of free seats."""
        return self.capacity - len(self.students)

    @property
    def is_full(self) -> bool:
        """Return True when no seat is free."""
        return len(self.students) >= self.capacity
