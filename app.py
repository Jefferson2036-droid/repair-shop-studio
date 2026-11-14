
import os

from flask import (
    Flask,
    render_template,
    request,
    redirect,
    url_for,
    flash,
    abort
)

from database import InquiryRepository
from services import InquiryService


def create_app(database_path=None):
    app = Flask(__name__)

    app.secret_key = "bench-and-bolt-local-development"

    if database_path is None:
        database_path = os.path.join(
            app.instance_path,
            "bench_bolt.db"
        )

    os.makedirs(os.path.dirname(database_path), exist_ok=True)

    repository = InquiryRepository(database_path)
    service = InquiryService(repository)

    app.extensions["inquiry_repository"] = repository
    app.extensions["inquiry_service"] = service

    @app.route("/")
    def home():
        inquiries = repository.get_all_inquiries()
        return render_template("index.html", inquiries=inquiries)

    @app.route("/new", methods=["GET", "POST"])
    def new_inquiry():
        if request.method == "POST":
            try:
                inquiry_id = service.create_inquiry(
                    request.form.get("rider_label", ""),
                    request.form.get("bike_type", ""),
                    request.form.get("problem_description", ""),
                    request.form.get("preferred_day", "")
                )

                flash("Repair inquiry successfully saved.", "success")
                return redirect(url_for("inquiry_detail", inquiry_id=inquiry_id))

            except ValueError as error:
                flash(str(error), "error")

        return render_template("new_inquiry.html")

    @app.route("/inquiry/<int:inquiry_id>")
    def inquiry_detail(inquiry_id):
        inquiry = repository.get_inquiry(inquiry_id)

        if inquiry is None:
            abort(404)

        return render_template("detail.html", inquiry=inquiry)

    @app.route("/inquiry/<int:inquiry_id>/status", methods=["POST"])
    def update_inquiry_status(inquiry_id):
        new_status = request.form.get("status", "")

        try:
            service.change_status(inquiry_id, new_status)
            flash("Inquiry status successfully updated.", "success")

        except ValueError as error:
            flash(str(error), "error")

        return redirect(url_for("inquiry_detail", inquiry_id=inquiry_id))

    return app


if __name__ == "__main__":
    app = create_app()
    app.run(host="127.0.0.1", port=5000, debug=True)
