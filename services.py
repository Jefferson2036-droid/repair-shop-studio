
import uuid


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
                       problem_description, preferred_day=""):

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

        return inquiry_id

    def change_status(self, inquiry_id, new_status):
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

        return new_status
