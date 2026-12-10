
# Bench & Bolt – Repair Inquiry Manager

## Project Overview

Bench & Bolt is a local bike repair inquiry management application built for a fictional neighborhood repair shop.

The application helps shop staff organize repair inquiries, review submitted information, and track each inquiry through its status.

The goal is to replace scattered paper notes with one organized system.

## Team

| Member | GitHub | Built | Reviewed |
|---|---|---|---|
| Sarosh Aboobakker | https://github.com/SaroshAboobakker | Inquiry intake, repair queue, status rules, SQLite repository, original tests | Jefferson's dashboard and staff sign-in (PR #2) |
| Jefferson Rodas | https://github.com/Jefferson2036-droid | Service desk dashboard, staff sign-in and profiles, activity log, Review 1 plan | Sarosh's intake, queue and status rules |

## Features

- Staff sign-in with three staff profiles (no public sign-up).
- Service desk dashboard: sidebar menu, status count cards that filter the queue, search by reference, rider or problem, and a split view with the queue on the left and the selected inquiry on the right.
- Progress bar for each inquiry (Pending review → Accepted → Completed, or Declined).
- Activity log on each inquiry showing who created it and who changed its status.
- Create new repair inquiries.
- Automatically generate a unique inquiry ID.
- Select a bike type: City, Road, or Other.
- Enter a problem description.
- Add an optional preferred day.
- View all inquiries in a repair queue.
- Open individual inquiry details.
- Accept or decline pending inquiries.
- Mark accepted inquiries as completed.
- Save inquiries and statuses using SQLite.
- Preserve saved information after restarting the application.
- Reject invalid information and unsupported status changes.

## Technologies Used

- Python 3
- Flask
- SQLite
- HTML
- CSS
- pytest

## Project Structure

- `app.py` – Main Flask application and website routes.
- `database.py` – SQLite database and inquiry repository.
- `services.py` – Validation and repair inquiry business rules.
- `templates/` – HTML pages.
- `static/` – Website styling.
- `tests/` – Automated application and service tests.
- `SPEC.md` – Project requirements and design decisions.
- `customer-kit/` – Simulated customer scenario and agreements.

## How to Run the Application

These steps are for someone running Bench & Bolt for the first time. You need Python 3.10 or newer and Git.

### 1. Get the code

```bash
git clone https://github.com/SaroshAboobakker/repair-shop-studio.git
cd repair-shop-studio
```

No Git? On GitHub, click **Code → Download ZIP**, unzip it, and open Terminal in that folder.

### 2. Create and activate a virtual environment

macOS / Linux:

```bash
python3 -m venv venv
source venv/bin/activate
```

Windows (PowerShell):

```powershell
python -m venv venv
venv\Scripts\Activate.ps1
```

### 3. Install the required packages

```bash
python -m pip install -r requirements.txt
```

### 4. Create the staff profiles

There is no sign-up page. Create the three staff profiles from the terminal (run it once; running it again resets the passwords below):

```bash
python seed_staff.py
```

### 5. Start the application

```bash
python app.py
```

Open http://127.0.0.1:5000 and sign in with any of these **demo** profiles:

| Profile | Role | Username | Password |
|---|---|---|---|
| Avery Brooks | Shop coordinator | `avery.coord` | `Avery-Bench-2026` |
| Jordan Lee | Front desk | `jordan.desk` | `Jordan-Bench-2026` |
| Sam Patel | Mechanic | `sam.mechanic` | `Sam-Bench-2026` |

These passwords are public on purpose so classmates and the instructor can try this class prototype. All data is fictional. The database stores only a hash of each password. A real shop would give each person their own private password.

All three profiles can do the same things; the role is shown in the sidebar. Stop the app with **Ctrl+C**. Saved inquiries are kept in `instance/bench_bolt.db`, so they are still there when you start it again.

### 6. Try it: one task for a new person

You work at the Bench & Bolt front desk. A rider brings in a city bike whose rear brake squeaks.

1. Sign in as `jordan.desk`, enter the repair inquiry, and find it in the queue.
2. Try to save an inquiry with no problem description. It should be refused.
3. Accept the brake inquiry, then mark it completed. The activity log shows who did each step.
4. Try to complete a different inquiry that is still Pending review. The app only offers Accept or Decline.
5. Stop the app with Ctrl+C, start it again, and check that the brake inquiry is still Completed.

### Troubleshooting

- **`python3: command not found`** (Windows): use `python` instead of `python3`.
- **Port 5000 already in use** (some Macs use it for AirPlay Receiver): turn off AirPlay Receiver in System Settings, or run `flask --app app run --port 5001` and open http://127.0.0.1:5001.
- **"No staff profiles exist yet"** on the sign-in page: run `python seed_staff.py` in the project folder.
- **Start over with an empty shop:** stop the app, delete `instance/bench_bolt.db`, then run `python seed_staff.py` again.

## Running the Tests

[![Tests](https://github.com/SaroshAboobakker/repair-shop-studio/actions/workflows/tests.yml/badge.svg)](https://github.com/SaroshAboobakker/repair-shop-studio/actions/workflows/tests.yml)

GitHub Actions runs the whole suite on every push to `main` and on every pull request (`.github/workflows/tests.yml`). To run it yourself, with the virtual environment activated:

```bash
python -m pytest -v
```

The current automated test suite contains 35 tests covering application routes, input validation, status changes, database persistence, staff sign-in, search and filters, the activity log, and which buttons each status shows.

## Repair Inquiry Status Rules

New inquiries begin as **Pending review**.

The allowed status changes are:

- Pending review → Accepted
- Pending review → Declined
- Accepted → Completed

Declined and Completed inquiries cannot be changed to another status.

Accepting an inquiry does not confirm an appointment or payment.

## Design and Architecture

The application uses the Repository Pattern to separate database operations from the main application logic.

The main flow is:

Flask Routes → Inquiry Service → Inquiry Repository → SQLite Database

This keeps the application organized and makes the business rules easier to test.

## Project Limitations

- This is a local prototype.
- All information is fictional and used for educational purposes.
- There are no customer accounts. Staff sign in with one of three staff profiles, created from the terminal. There is no sign-up page, no password reset screen, and the roles do not change what a person can do.
- There are no online bookings or payments.
- The application does not send messages to customers.
- The application does not manage inventory or repair quotes.
- It is not designed for public deployment.

## Project Documentation

See `SPEC.md` for the detailed requirements, user stories, architecture, and testing plan.

See `customer-kit/CUSTOMER-NOTES.md` for the simulated customer agreements.
