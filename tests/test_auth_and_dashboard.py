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
    printed = seed_staff.main(database_path)

    assert len(printed) == 3
    app = create_app(database_path)
    assert app.extensions["staff_repository"].count_staff() == 3

    for profile, password, note in printed:
        assert note == "created"
        staff_id = app.extensions["staff_service"].authenticate(profile["username"], password)
        assert staff_id is not None


def test_seed_twice_does_not_duplicate_or_change_passwords(tmp_path):
    database_path = str(tmp_path / "test.db")
    first = seed_staff.main(database_path)
    second = seed_staff.main(database_path)

    app = create_app(database_path)
    assert app.extensions["staff_repository"].count_staff() == 3
    assert all(password is None for _, password, _ in second)

    profile, password, _ = first[0]
    assert app.extensions["staff_service"].authenticate(profile["username"], password) is not None


def test_reset_passwords_replaces_old_password(tmp_path):
    database_path = str(tmp_path / "test.db")
    first = seed_staff.main(database_path)
    reset = seed_staff.main(database_path, reset=True)

    service = create_app(database_path).extensions["staff_service"]
    profile, old_password, _ = first[0]
    _, new_password, _ = reset[0]

    assert service.authenticate(profile["username"], old_password) is None
    assert service.authenticate(profile["username"], new_password) is not None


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
    assert b"Repair inquiry queue" in page.data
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
