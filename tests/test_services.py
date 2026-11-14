
import pytest

from database import InquiryRepository
from services import InquiryService


def create_service(tmp_path):
    database_path = tmp_path / "test.db"
    repository = InquiryRepository(str(database_path))
    service = InquiryService(repository)
    return repository, service


def test_create_valid_inquiry(tmp_path):
    repository, service = create_service(tmp_path)

    inquiry_id = service.create_inquiry(
        "Rider 001",
        "city",
        "Front brake needs repair",
        "Friday"
    )

    inquiry = repository.get_inquiry(inquiry_id)

    assert inquiry["rider_label"] == "Rider 001"
    assert inquiry["bike_type"] == "city"
    assert inquiry["status"] == "Pending review"


def test_reject_blank_description(tmp_path):
    repository, service = create_service(tmp_path)

    with pytest.raises(ValueError):
        service.create_inquiry(
            "Rider 002", "city", "   ", ""
        )

    assert repository.get_all_inquiries() == []


def test_reject_unsupported_bike_type(tmp_path):
    repository, service = create_service(tmp_path)

    with pytest.raises(ValueError):
        service.create_inquiry(
            "Rider 003", "motorcycle", "Flat tire", ""
        )

    assert repository.get_all_inquiries() == []


def test_reject_description_over_240_characters(tmp_path):
    repository, service = create_service(tmp_path)

    with pytest.raises(ValueError):
        service.create_inquiry(
            "Rider 004", "road", "A" * 241, ""
        )

    assert repository.get_all_inquiries() == []


def test_reject_preferred_day_over_40_characters(tmp_path):
    repository, service = create_service(tmp_path)

    with pytest.raises(ValueError):
        service.create_inquiry(
            "Rider 005", "city", "Brake problem", "F" * 41
        )

    assert repository.get_all_inquiries() == []


def test_valid_status_transitions(tmp_path):
    repository, service = create_service(tmp_path)

    inquiry_id = service.create_inquiry(
        "Rider 006", "road", "Gear problem", ""
    )

    service.change_status(inquiry_id, "Accepted")
    service.change_status(inquiry_id, "Completed")

    inquiry = repository.get_inquiry(inquiry_id)

    assert inquiry["status"] == "Completed"


def test_cannot_complete_pending_inquiry(tmp_path):
    repository, service = create_service(tmp_path)

    inquiry_id = service.create_inquiry(
        "Rider 007", "city", "Brake problem", ""
    )

    with pytest.raises(ValueError):
        service.change_status(inquiry_id, "Completed")

    inquiry = repository.get_inquiry(inquiry_id)

    assert inquiry["status"] == "Pending review"


def test_declined_inquiry_cannot_change_status(tmp_path):
    repository, service = create_service(tmp_path)

    inquiry_id = service.create_inquiry(
        "Rider 008", "other", "Wheel problem", ""
    )

    service.change_status(inquiry_id, "Declined")

    with pytest.raises(ValueError):
        service.change_status(inquiry_id, "Accepted")

    inquiry = repository.get_inquiry(inquiry_id)

    assert inquiry["status"] == "Declined"


def test_inquiry_survives_database_reconnection(tmp_path):
    repository, service = create_service(tmp_path)

    inquiry_id = service.create_inquiry(
        "Rider 009", "city", "Chain problem", ""
    )

    service.change_status(inquiry_id, "Accepted")

    new_repository = InquiryRepository(
        str(tmp_path / "test.db")
    )

    inquiry = new_repository.get_inquiry(inquiry_id)

    assert inquiry["rider_label"] == "Rider 009"
    assert inquiry["status"] == "Accepted"

def test_completed_inquiry_cannot_change_status(tmp_path):
    repository, service = create_service(tmp_path)

    inquiry_id = service.create_inquiry(
        "Rider 010", "road", "Gear problem", ""
    )

    service.change_status(inquiry_id, "Accepted")
    service.change_status(inquiry_id, "Completed")

    with pytest.raises(ValueError):
        service.change_status(inquiry_id, "Accepted")

    inquiry = repository.get_inquiry(inquiry_id)

    assert inquiry["status"] == "Completed"
