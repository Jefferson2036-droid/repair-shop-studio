
# Bench & Bolt – Repair Inquiry Manager

## Project Overview

Bench & Bolt is a local bike repair inquiry management application built for a fictional neighborhood repair shop.

The application helps shop staff organize repair inquiries, review submitted information, and track each inquiry through its status.

The goal is to replace scattered paper notes with one organized system.

## Features

- Staff sign-in, with a one-time setup screen for the first staff account.
- Employee dashboard: sidebar menu, inquiry counts, and a queue table you can filter by status.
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

### 1. Clone or download the project

Open Terminal and navigate to the project folder.

### 2. Create a virtual environment

```bash
python3 -m venv venv
```

### 3. Activate the virtual environment

```bash
source venv/bin/activate
```

### 4. Install the required packages

```bash
python -m pip install -r requirements.txt
```

### 5. Start the application

```bash
python app.py
```

### 6. Open the website

Visit:

http://127.0.0.1:5000

### 7. Create the staff account (first run only)

The first visit opens a "Create the staff account" screen. Pick a username and a password of at least 8 characters. After that, the screen closes and everyone signs in on the login page. Passwords are stored hashed, never in plain text.

To start over with a fresh account, stop the app and delete `instance/bench_bolt.db` (this also deletes the saved inquiries).

## Running the Tests

With the virtual environment activated, run:

```bash
python -m pytest -v
```

The current automated test suite contains 27 tests covering application routes, input validation, status changes, database persistence, staff sign-in, and the dashboard filters.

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
- There are no customer accounts. Staff sign in with one shared staff account; there is no password reset or multiple staff roles yet.
- There are no online bookings or payments.
- The application does not send messages to customers.
- The application does not manage inventory or repair quotes.
- It is not designed for public deployment.

## Project Documentation

See `SPEC.md` for the detailed requirements, user stories, architecture, and testing plan.

See `customer-kit/CUSTOMER-NOTES.md` for the simulated customer agreements.
