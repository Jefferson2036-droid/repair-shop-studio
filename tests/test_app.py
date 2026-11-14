
from app import create_app


def test_home_page_loads(tmp_path):
    app = create_app(str(tmp_path / "test.db"))
    app.config["TESTING"] = True

    client = app.test_client()
    response = client.get("/")

    assert response.status_code == 200
    assert b"Repair Inquiry Queue" in response.data


def test_valid_inquiry_can_be_submitted(tmp_path):
    app = create_app(str(tmp_path / "test.db"))
    app.config["TESTING"] = True

    client = app.test_client()

    response = client.post("/new", data={
        "rider_label": "Rider Test",
        "bike_type": "city",
        "problem_description": "Front brake needs repair",
        "preferred_day": "Friday"
    })

    assert response.status_code == 302

    repository = app.extensions["inquiry_repository"]
    inquiries = repository.get_all_inquiries()

    assert len(inquiries) == 1
    assert inquiries[0]["status"] == "Pending review"


def test_invalid_inquiry_is_not_saved(tmp_path):
    app = create_app(str(tmp_path / "test.db"))
    app.config["TESTING"] = True

    client = app.test_client()

    response = client.post("/new", data={
        "rider_label": "Rider Test",
        "bike_type": "motorcycle",
        "problem_description": "Engine problem",
        "preferred_day": ""
    })

    assert response.status_code == 200

    repository = app.extensions["inquiry_repository"]

    assert repository.get_all_inquiries() == []


def test_website_rejects_invalid_status_change(tmp_path):
    app = create_app(str(tmp_path / "test.db"))
    app.config["TESTING"] = True

    client = app.test_client()

    repository = app.extensions["inquiry_repository"]
    service = app.extensions["inquiry_service"]

    inquiry_id = service.create_inquiry(
        "Rider Test",
        "city",
        "Brake problem",
        ""
    )

    response = client.post(
        f"/inquiry/{inquiry_id}/status",
        data={"status": "Completed"}
    )

    assert response.status_code == 302

    inquiry = repository.get_inquiry(inquiry_id)

    assert inquiry["status"] == "Pending review"

