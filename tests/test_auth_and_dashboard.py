"""Tests for the staff sign-in and the employee dashboard (Jefferson)."""

from app import create_app
import seed_staff


def make_app(tmp_path):
    app = create_app(str(tmp_path / "test.db"))
    app.config["TESTING"] = True
    return app


def get_csrf(client, path):
    """Load a page so the session holds a CSRF token, then return it."""
    client.get(path)
    with client.session_transaction() as session:
        return session["csrf_token"]


def create_account(app):
    app.extensions["staff_service"].create_staff(
        "coordinator", "Test Coordinator", "Shop coordinator", "bench-and-bolt-1"
    )


def sign_in(client, password="bench-and-bolt-1"):
    token = get_csrf(client, "/login")
    return client.post("/login", data={
        "username": "coordinator",
        "password": password,
        "csrf_token": token
    })


def test_first_visit_goes_to_login(tmp_path):
    client = make_app(tmp_path).test_client()

    response = client.get("/")
    assert response.status_code == 302
    assert response.headers["Location"].endswith("/login")


def test_there_is_no_sign_up_page(tmp_path):
    client = make_app(tmp_path).test_client()
    assert client.get("/setup").status_code == 404
    assert client.get("/register").status_code == 404
    assert client.get("/signup").status_code == 404


def test_login_page_explains_how_to_create_profiles(tmp_path):
    client = make_app(tmp_path).test_client()
    assert b"seed_staff.py" in client.get("/login").data


def test_seed_creates_three_profiles_that_can_sign_in(tmp_path):
    database_path = str(tmp_path / "test.db")
    results = seed_staff.main(database_path)

    assert [note for _, note in results] == ["created"] * 3
    app = create_app(database_path)
    assert app.extensions["staff_repository"].count_staff() == 3

    for profile, _ in results:
        assert app.extensions["staff_service"].authenticate(profile["username"], profile["password"]) is not None


def test_seed_twice_does_not_duplicate_and_restores_demo_password(tmp_path):
    database_path = str(tmp_path / "test.db")
    seed_staff.main(database_path)

    app = create_app(database_path)
    service = app.extensions["staff_service"]
    profile = service.PROFILES[0]
    service.set_password(profile["username"], "changed-password-1")

    seed_staff.main(database_path)

    assert app.extensions["staff_repository"].count_staff() == 3
    assert service.authenticate(profile["username"], profile["password"]) is not None
    assert service.authenticate(profile["username"], "changed-password-1") is None


def test_demo_passwords_are_stored_as_hashes(tmp_path):
    database_path = str(tmp_path / "test.db")
    seed_staff.main(database_path)
    repository = create_app(database_path).extensions["staff_repository"]

    for profile in seed_staff.StaffService.PROFILES:
        stored = repository.get_by_username(profile["username"])["password_hash"]
        assert profile["password"] not in stored


def test_short_password_or_duplicate_username_is_rejected(tmp_path):
    app = make_app(tmp_path)
    service = app.extensions["staff_service"]

    try:
        service.create_staff("coordinator", "Test", "Shop coordinator", "short")
        assert False, "short password should be rejected"
    except ValueError:
        pass

    create_account(app)
    try:
        service.create_staff("coordinator", "Copy", "Shop coordinator", "long-enough-1")
        assert False, "duplicate username should be rejected"
    except ValueError:
        pass

    assert app.extensions["staff_repository"].count_staff() == 1


def test_password_is_not_stored_in_plain_text(tmp_path):
    app = make_app(tmp_path)
    create_account(app)

    staff = app.extensions["staff_repository"].get_by_username("coordinator")
    assert staff["password_hash"] != "bench-and-bolt-1"
    assert "bench-and-bolt-1" not in staff["password_hash"]


def test_wrong_password_is_rejected(tmp_path):
    app = make_app(tmp_path)
    create_account(app)
    client = app.test_client()

    response = sign_in(client, password="wrong-password")

    assert response.status_code == 200
    assert b"Wrong username or password" in response.data
    assert client.get("/").status_code == 302


def test_correct_password_opens_dashboard(tmp_path):
    app = make_app(tmp_path)
    create_account(app)
    client = app.test_client()

    response = sign_in(client)
    assert response.status_code == 302

    page = client.get("/")
    assert page.status_code == 200
    assert b"Repair queue" in page.data
    assert b"Test Coordinator" in page.data


def test_every_staff_page_requires_sign_in(tmp_path):
    app = make_app(tmp_path)
    create_account(app)
    inquiry_id = app.extensions["inquiry_service"].create_inquiry(
        "Rider 001", "city", "Flat tire", ""
    )
    client = app.test_client()

    for path in ["/", "/new", f"/inquiry/{inquiry_id}", "/?status=Accepted"]:
        response = client.get(path)
        assert response.status_code == 302, path
        assert response.headers["Location"].endswith("/login"), path


def test_signed_out_user_cannot_change_status(tmp_path):
    app = make_app(tmp_path)
    create_account(app)
    inquiry_id = app.extensions["inquiry_service"].create_inquiry(
        "Rider 001", "city", "Flat tire", ""
    )
    client = app.test_client()
    token = get_csrf(client, "/login")

    client.post(f"/inquiry/{inquiry_id}/status", data={
        "status": "Accepted",
        "csrf_token": token
    })

    inquiry = app.extensions["inquiry_repository"].get_inquiry(inquiry_id)
    assert inquiry["status"] == "Pending review"


def test_form_without_csrf_token_is_rejected(tmp_path):
    app = make_app(tmp_path)
    create_account(app)
    client = app.test_client()
    sign_in(client)

    response = client.post("/new", data={
        "rider_label": "Rider 001",
        "bike_type": "city",
        "problem_description": "Flat tire",
        "preferred_day": ""
    })

    assert response.status_code == 400
    assert app.extensions["inquiry_repository"].get_all_inquiries() == []


def test_sign_out_ends_session(tmp_path):
    app = make_app(tmp_path)
    create_account(app)
    client = app.test_client()
    sign_in(client)
    client.get("/")

    with client.session_transaction() as session:
        token = session["csrf_token"]

    response = client.post("/logout", data={"csrf_token": token})
    assert response.headers["Location"].endswith("/login")
    assert client.get("/").status_code == 302


def test_status_filter_shows_only_that_status(tmp_path):
    app = make_app(tmp_path)
    create_account(app)
    service = app.extensions["inquiry_service"]
    pending_id = service.create_inquiry("Rider 001", "city", "Flat tire", "")
    accepted_id = service.create_inquiry("Rider 002", "road", "Chain slips", "")
    service.change_status(accepted_id, "Accepted")
    repository = app.extensions["inquiry_repository"]
    pending_ref = repository.get_inquiry(pending_id)["inquiry_ref"].encode()
    accepted_ref = repository.get_inquiry(accepted_id)["inquiry_ref"].encode()

    client = app.test_client()
    sign_in(client)

    page = client.get("/?status=Accepted").data
    assert accepted_ref in page
    assert pending_ref not in page

    page = client.get("/?status=nonsense").data
    assert accepted_ref in page and pending_ref in page


def test_queue_and_detail_show_same_status(tmp_path):
    app = make_app(tmp_path)
    create_account(app)
    service = app.extensions["inquiry_service"]
    inquiry_id = service.create_inquiry("Rider 001", "city", "Flat tire", "")
    service.change_status(inquiry_id, "Accepted")

    client = app.test_client()
    sign_in(client)

    assert b'class="status accepted"' in client.get("/").data
    assert b'class="status accepted"' in client.get(f"/inquiry/{inquiry_id}").data


def test_search_finds_by_ref_rider_or_problem(tmp_path):
    app = make_app(tmp_path)
    create_account(app)
    service = app.extensions["inquiry_service"]
    brake_id = service.create_inquiry("Rider 014", "city", "Rear brake squeaks", "")
    chain_id = service.create_inquiry("Rider 011", "road", "Chain skips", "")
    repository = app.extensions["inquiry_repository"]
    brake_ref = repository.get_inquiry(brake_id)["inquiry_ref"].encode()
    chain_ref = repository.get_inquiry(chain_id)["inquiry_ref"].encode()

    client = app.test_client()
    sign_in(client)

    page = client.get("/?q=brake").data
    assert brake_ref in page and chain_ref not in page

    page = client.get("/?q=rider 011").data
    assert chain_ref in page and brake_ref not in page

    page = client.get("/?q=nothing-matches").data
    assert b"No inquiries match" in page


def test_activity_log_records_who_changed_the_status(tmp_path):
    app = make_app(tmp_path)
    create_account(app)
    inquiry_id = app.extensions["inquiry_service"].create_inquiry("Rider 001", "city", "Flat tire", "")

    client = app.test_client()
    sign_in(client)
    client.get(f"/inquiry/{inquiry_id}")
    with client.session_transaction() as session:
        token = session["csrf_token"]

    client.post(f"/inquiry/{inquiry_id}/status", data={"status": "Accepted", "csrf_token": token})

    events = app.extensions["inquiry_repository"].get_events(inquiry_id)
    assert [event["description"] for event in events] == ["Accepted by Test Coordinator", "Created"]
    assert b"Accepted by Test Coordinator" in client.get(f"/inquiry/{inquiry_id}").data


def test_rejected_status_change_adds_no_activity(tmp_path):
    app = make_app(tmp_path)
    service = app.extensions["inquiry_service"]
    inquiry_id = service.create_inquiry("Rider 001", "city", "Flat tire", "")

    try:
        service.change_status(inquiry_id, "Completed", actor="Test")
        assert False, "Pending review cannot jump to Completed"
    except ValueError:
        pass

    events = app.extensions["inquiry_repository"].get_events(inquiry_id)
    assert len(events) == 1


def test_detail_page_shows_only_allowed_buttons(tmp_path):
    app = make_app(tmp_path)
    create_account(app)
    service = app.extensions["inquiry_service"]
    inquiry_id = service.create_inquiry("Rider 001", "city", "Flat tire", "")

    client = app.test_client()
    sign_in(client)

    page = client.get(f"/inquiry/{inquiry_id}").data
    assert b"Accept repair" in page and b"Decline" in page and b"Mark repair completed" not in page

    service.change_status(inquiry_id, "Accepted")
    page = client.get(f"/inquiry/{inquiry_id}").data
    assert b"Mark repair completed" in page and b"Accept repair" not in page

    service.change_status(inquiry_id, "Completed")
    page = client.get(f"/inquiry/{inquiry_id}").data
    assert b"Final status" in page


def test_unknown_inquiry_returns_404(tmp_path):
    app = make_app(tmp_path)
    create_account(app)
    client = app.test_client()
    sign_in(client)
    assert client.get("/inquiry/999").status_code == 404
