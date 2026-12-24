"""Command-line interface. Run: python main.py  Author: Zainab Afzal."""
import hmac
import os

from app.models import RegistrationError, ValidationError
from app.service import RegistrationService

MENU = "\n1) List events  2) Register  3) Cancel  4) Add event (admin)  0) Exit"


def read_int(prompt: str) -> int:
    """Ask for a whole number; raise ValidationError otherwise."""
    try:
        return int(input(prompt).strip())
    except ValueError:
        raise ValidationError("Please enter a whole number.") from None


def is_admin() -> bool:
    """Check the typed PIN against the ADMIN_PIN environment variable."""
    pin = os.environ.get("ADMIN_PIN", "")
    return bool(pin) and hmac.compare_digest(input("Admin PIN: ").encode(), pin.encode())


def main() -> None:
    """Run the menu loop until the user exits."""
    service = RegistrationService()
    service.add_event("AI Workshop", 2)
    service.add_event("Coding Competition", 30)
    print("Campus Event Registration - Zainab Afzal (SP24-BSE-034)")
    while True:
        print(MENU)
        try:
            choice = input("Choice: ").strip()
            if choice == "0":
                break
            if choice == "1":
                for e in service.list_events():
                    print(f"[{e.event_id}] {e.name} - {e.seats_left}/{e.capacity} seats free")
            elif choice in ("2", "3"):
                action = service.register if choice == "2" else service.cancel
                action(read_int("Event ID: "), input("Student name: "))
                print("Registered successfully." if choice == "2" else "Registration cancelled.")
            elif choice == "4":
                if not is_admin():
                    print("Access denied.")
                    continue
                event = service.add_event(input("Event name: "), read_int("Capacity: "))
                print(f"Event added with ID {event.event_id}.")
            else:
                print("Unknown option.")
        except RegistrationError as error:
            print(f"Error: {error}")
        except (EOFError, KeyboardInterrupt):
            break


if __name__ == "__main__":
    main()
