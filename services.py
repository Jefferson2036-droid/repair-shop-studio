
import uuid

from werkzeug.security import check_password_hash, generate_password_hash


class InquiryService:
    """Validates inquiries and enforces repair shop rules."""

    ALLOWED_BIKE_TYPES = ["city", "road", "other"]

    ALLOWED_TRANSITIONS = {
        "Pending review": ["Accepted", "Declined"],
        "Accepted": ["Completed"],
        "Declined": [],
        "Completed": []
    }

    def __init__(self, repository):
        self.repository = repository

    def create_inquiry(self, rider_label, bike_type,
                       problem_description, preferred_day="", actor=None):

        rider_label = rider_label.strip()
        bike_type = bike_type.strip().lower()
        problem_description = problem_description.strip()
        preferred_day = preferred_day.strip()

        if not rider_label:
            raise ValueError("Rider label is required.")

        if bike_type not in self.ALLOWED_BIKE_TYPES:
            raise ValueError("Choose city, road, or other for bike type.")

        if not problem_description:
            raise ValueError("Problem description is required.")

        if len(problem_description) > 240:
            raise ValueError("Problem description must be 240 characters or fewer.")

        if len(preferred_day) > 40:
            raise ValueError("Preferred day must be 40 characters or fewer.")

        inquiry_ref = "BB-" + uuid.uuid4().hex[:8].upper()

        inquiry_id = self.repository.create_inquiry(
            inquiry_ref,
            rider_label,
            bike_type,
            problem_description,
            preferred_day
        )

        self.repository.add_event(
            inquiry_id, f"Created by {actor}" if actor else "Created"
        )

        return inquiry_id

    def change_status(self, inquiry_id, new_status, actor=None):
        inquiry = self.repository.get_inquiry(inquiry_id)

        if inquiry is None:
            raise ValueError("Inquiry not found.")

        current_status = inquiry["status"]

        allowed = self.ALLOWED_TRANSITIONS.get(current_status, [])

        if new_status not in allowed:
            raise ValueError(
                f"Cannot change status from {current_status} to {new_status}."
            )

        updated = self.repository.update_status(
            inquiry_id,
            current_status,
            new_status
        )

        if not updated:
            raise ValueError("Status update failed. Please try again.")

        self.repository.add_event(
            inquiry_id,
            f"{new_status} by {actor}" if actor else new_status
        )

        return new_status


class StaffService:
    """Creates the staff profiles and checks staff sign-in.

    There is no public sign-up. Staff profiles are created from the
    terminal with seed_staff.py.
    """

    MIN_PASSWORD_LENGTH = 8

    # The three staff profiles for the shop (fictional people).
    # DEMO PASSWORDS: published on purpose so classmates and the
    # instructor can sign in to this class prototype. Fictional data
    # only. A real shop would never keep passwords in the code.
    PROFILES = [
        {"username": "avery.coord", "display_name": "Avery Brooks", "role": "Shop coordinator", "password": "Avery-Bench-2026"},
        {"username": "jordan.desk", "display_name": "Jordan Lee", "role": "Front desk", "password": "Jordan-Bench-2026"},
        {"username": "sam.mechanic", "display_name": "Sam Patel", "role": "Mechanic", "password": "Sam-Bench-2026"},
    ]

    def __init__(self, repository):
        self.repository = repository

    def has_staff(self):
        return self.repository.count_staff() > 0

    def create_staff(self, username, display_name, role, password):
        username = username.strip().lower()

        if not (3 <= len(username) <= 30) or not username.replace("_", "").replace(".", "").isalnum():
            raise ValueError("Username must be 3–30 letters, numbers, dots or underscores.")

        if len(password) < self.MIN_PASSWORD_LENGTH:
            raise ValueError(f"Password must be at least {self.MIN_PASSWORD_LENGTH} characters.")

        if self.repository.get_by_username(username) is not None:
            raise ValueError(f"Username {username} already exists.")

        return self.repository.create_staff(
            username, display_name, role, generate_password_hash(password)
        )

    def set_password(self, username, password):
        if len(password) < self.MIN_PASSWORD_LENGTH:
            raise ValueError(f"Password must be at least {self.MIN_PASSWORD_LENGTH} characters.")
        self.repository.set_password_hash(username, generate_password_hash(password))

    def authenticate(self, username, password):
        """Return the staff id for a correct username and password, else None."""
        staff = self.repository.get_by_username(username.strip().lower())

        if staff is None or not check_password_hash(staff["password_hash"], password):
            return None

        return staff["id"]
