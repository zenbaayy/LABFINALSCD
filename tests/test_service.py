"""Tests for the registration rules. Author: Zainab Afzal."""
import pytest

from app.models import (DuplicateRegistrationError, EventFullError,
                        EventNotFoundError, RegistrationError, ValidationError)
from app.service import RegistrationService


@pytest.fixture
def service():
    s = RegistrationService()
    s.add_event("AI Workshop", 2)
    return s


def test_create_and_list(service):
    assert [(e.event_id, e.name) for e in service.list_events()] == [(1, "AI Workshop")]


def test_successful_registration(service):
    service.register(1, "Ali")
    assert service.get_event(1).seats_left == 1


def test_duplicate_registration(service):
    service.register(1, "Ali")
    with pytest.raises(DuplicateRegistrationError):
        service.register(1, "Ali")


def test_invalid_event_id(service):
    with pytest.raises(EventNotFoundError):
        service.register(99, "Ali")


def test_capacity_limit(service):
    service.register(1, "Ali")
    service.register(1, "Sara")
    with pytest.raises(EventFullError):
        service.register(1, "Hina")


def test_cancellation(service):
    service.register(1, "Ali")
    service.cancel(1, "Ali")
    assert service.get_event(1).seats_left == 2


@pytest.mark.parametrize("name", ["", "   ", "x" * 61, "a\x00b"])
def test_bad_names(service, name):
    with pytest.raises(ValidationError):
        service.register(1, name)
