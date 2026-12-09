import functools
import hmac
import os
import secrets
from datetime import date, datetime, timezone

from flask import (
    Flask,
    render_template,
    request,
    redirect,
    url_for,
    flash,
    abort,
    session,
    g
)

from database import InquiryRepository, StaffRepository
from services import InquiryService, StaffService


STATUS_FILTERS = ["Pending review", "Accepted", "Completed", "Declined"]


def load_secret_key(instance_path):
    """Use SECRET_KEY if set, otherwise a random key saved in the instance folder."""
    if os.environ.get("SECRET_KEY"):
        return os.environ["SECRET_KEY"]

    key_path = os.path.join(instance_path, "secret_key")

    if not os.path.exists(key_path):
        os.makedirs(instance_path, exist_ok=True)
        with open(key_path, "w") as key_file:
            key_file.write(secrets.token_hex(32))

    with open(key_path) as key_file:
        return key_file.read().strip()


def create_app(database_path=None):
    app = Flask(__name__)

    app.secret_key = load_secret_key(app.instance_path)
    app.config["SESSION_COOKIE_SAMESITE"] = "Lax"

    if database_path is None:
        database_path = os.path.join(
            app.instance_path,
            "bench_bolt.db"
        )

    os.makedirs(os.path.dirname(database_path), exist_ok=True)

    repository = InquiryRepository(database_path)
    service = InquiryService(repository)
    staff_repository = StaffRepository(database_path)
    staff_service = StaffService(staff_repository)

    app.extensions["inquiry_repository"] = repository
    app.extensions["inquiry_service"] = service
    app.extensions["staff_repository"] = staff_repository
    app.extensions["staff_service"] = staff_service

    # --- Security helpers -------------------------------------------------

    def csrf_token():
        if "csrf_token" not in session:
            session["csrf_token"] = secrets.token_hex(16)
        return session["csrf_token"]

    app.jinja_env.globals["csrf_token"] = csrf_token

    @app.before_request
    def protect_forms_and_load_user():
        if request.method == "POST":
            sent = request.form.get("csrf_token", "")
            expected = session.get("csrf_token", "")
            if not expected or not hmac.compare_digest(sent, expected):
                abort(400, "The form expired. Go back, refresh the page and try again.")

        g.staff = None
        staff_id = session.get("staff_id")
        if staff_id is not None:
            g.staff = staff_repository.get_by_id(staff_id)
            if g.staff is None:
                session.clear()

    def login_required(view):
        @functools.wraps(view)
        def wrapped(*args, **kwargs):
            if g.staff is None:
                return redirect(url_for("login"))
            return view(*args, **kwargs)
        return wrapped

    @app.context_processor
    def dashboard_context():
        hour = datetime.now().hour
        return {
            "current_staff": g.get("staff"),
            "today": f"{date.today():%A, %B} {date.today().day}",
            "greeting": "Good morning" if hour < 12 else "Good afternoon" if hour < 18 else "Good evening"
        }

    @app.template_filter("ago")
    def time_ago(timestamp):
        """Turn a saved UTC timestamp into '12 min', '3 h' or '2 d'."""
        try:
            saved = datetime.strptime(timestamp, "%Y-%m-%d %H:%M:%S").replace(tzinfo=timezone.utc)
        except (TypeError, ValueError):
            return ""
        minutes = max(0, int((datetime.now(timezone.utc) - saved).total_seconds() // 60))
        if minutes < 1:
            return "just now"
        if minutes < 60:
            return f"{minutes} min ago"
        if minutes < 60 * 24:
            return f"{minutes // 60} h ago"
        return f"{minutes // (60 * 24)} d ago"

    # --- Sign in and sign out (no public sign-up) ------------------------------

    @app.route("/login", methods=["GET", "POST"])
    def login():
        if g.staff is not None:
            return redirect(url_for("home"))

        if request.method == "POST":
            staff_id = staff_service.authenticate(
                request.form.get("username", ""),
                request.form.get("password", "")
            )

            if staff_id is None:
                flash("Wrong username or password.", "error")
            else:
                session.clear()
                session["staff_id"] = staff_id
                return redirect(url_for("home"))

        return render_template("login.html", has_staff=staff_service.has_staff())

    @app.route("/logout", methods=["POST"])
    def logout():
        session.clear()
        flash("You are signed out.", "success")
        return redirect(url_for("login"))

    # --- Dashboard ------------------------------------------------------

    def render_dashboard(selected_id=None):
        """The service desk: filtered queue on the left, one inquiry on the right."""
        all_inquiries = repository.get_all_inquiries()
        status_filter = request.args.get("status", "")
        search = request.args.get("q", "").strip()

        if status_filter not in STATUS_FILTERS:
            status_filter = ""

        term = search.lower()
        inquiries = [
            inquiry for inquiry in all_inquiries
            if (not status_filter or inquiry["status"] == status_filter)
            and (not term or term in (
                inquiry["inquiry_ref"] + " " + inquiry["rider_label"] + " " + inquiry["problem_description"]
            ).lower())
        ]

        counts = {
            status: sum(1 for inquiry in all_inquiries if inquiry["status"] == status)
            for status in STATUS_FILTERS
        }

        selected = None
        if selected_id is not None:
            selected = repository.get_inquiry(selected_id)
            if selected is None:
                abort(404)
        elif inquiries:
            selected = inquiries[0]

        return render_template(
            "index.html",
            inquiries=inquiries,
            total=len(all_inquiries),
            counts=counts,
            status_filter=status_filter,
            status_filters=STATUS_FILTERS,
            search=search,
            selected=selected,
            events=repository.get_events(selected["id"]) if selected else [],
            steps=["Pending review", "Accepted", "Completed"]
        )

    @app.route("/")
    @login_required
    def home():
        return render_dashboard()

    @app.route("/new", methods=["GET", "POST"])
    @login_required
    def new_inquiry():
        if request.method == "POST":
            try:
                inquiry_id = service.create_inquiry(
                    request.form.get("rider_label", ""),
                    request.form.get("bike_type", ""),
                    request.form.get("problem_description", ""),
                    request.form.get("preferred_day", ""),
                    actor=g.staff["display_name"]
                )

                flash("Repair inquiry successfully saved.", "success")
                return redirect(url_for("inquiry_detail", inquiry_id=inquiry_id))

            except ValueError as error:
                flash(str(error), "error")

        return render_template("new_inquiry.html")

    @app.route("/inquiry/<int:inquiry_id>")
    @login_required
    def inquiry_detail(inquiry_id):
        return render_dashboard(selected_id=inquiry_id)

    @app.route("/inquiry/<int:inquiry_id>/status", methods=["POST"])
    @login_required
    def update_inquiry_status(inquiry_id):
        new_status = request.form.get("status", "")

        try:
            service.change_status(inquiry_id, new_status, actor=g.staff["display_name"])
            flash("Inquiry status successfully updated.", "success")

        except ValueError as error:
            flash(str(error), "error")

        return redirect(url_for(
            "inquiry_detail",
            inquiry_id=inquiry_id,
            status=request.form.get("return_status") or None,
            q=request.form.get("return_q") or None
        ))

    return app


if __name__ == "__main__":
    app = create_app()
    app.run(host="127.0.0.1", port=5000, debug=True)
