
# Bench & Bolt — Repair Inquiry Management System

## 1. Project Overview

Bench & Bolt is a fictional neighborhood bicycle repair shop.

The purpose of this project is to build a local staff-only application that allows a shop coordinator to enter, review, and track bicycle repair inquiries.

This project uses synthetic information and is an academic simulation, not a real customer system.

## 2. Customer and Scope

Customer: Maya Chen, fictional owner of Bench & Bolt.

Selected approach: Option A — Staff intake.

The coordinator enters repair inquiries, views the saved queue, and updates request statuses.

The application will not provide public rider access.

## 3. Technology

- Python
- Flask
- SQLite
- HTML and CSS
- pytest

## 4. User Stories and Acceptance Checks

### Story 1 — Create an Inquiry

As a shop coordinator, I want to enter a bicycle repair inquiry so that it can be reviewed.

Acceptance checks:
- A valid inquiry receives a unique ID.
- New inquiries begin as Pending review.
- Bike type must be city, road, or other.
- Problem description must contain 1–240 nonblank characters.
- Preferred day is optional and cannot exceed 40 characters.
- Invalid information must not create a database record.
- Preferred day must never be presented as a confirmed appointment.

### Story 2 — Review the Queue

As a shop coordinator, I want to see saved inquiries so that I can review repair requests.

Acceptance checks:
- The queue displays saved inquiries.
- Each inquiry displays its ID, bike type, problem description, preferred day, and status.
- Newer inquiries appear first.
- Saved inquiries remain available after application restart.

### Story 3 — Manage Status

As a shop coordinator, I want to update inquiry statuses so that I can track repair progress.

Allowed transitions:
- Pending review → Accepted
- Pending review → Declined
- Accepted → Completed

Acceptance checks:
- Valid transitions update the database.
- Completing a pending inquiry is rejected.
- Declined inquiries cannot be changed.
- Completed inquiries cannot be changed.
- Rejected transitions do not change stored information.

### Story 4 — View Inquiry Details

As a shop coordinator, I want to view individual inquiry details so that I can confirm the information and status.

Acceptance checks:
- Each inquiry has a detail view.
- The detail view and queue show the same saved status.
- The detail view displays the original inquiry information.
- The application provides an honest next step.
- No screen claims that an appointment or payment is confirmed.

## 5. Data Structure

Each repair inquiry stores:

- Database ID
- Generated inquiry reference
- Synthetic rider label
- Bike type
- Problem description
- Optional preferred day
- Current status
- Creation timestamp

## 6. Business Rules

- New inquiries always begin as Pending review.
- Only the approved status transitions are permitted.
- Declined and Completed are terminal statuses.
- Submitted inquiry details cannot be edited.
- Preferred day is not an appointment.
- Accepting an inquiry does not reserve a time or charge money.
- All records must use synthetic information.

## 7. Application Architecture

The application uses four main layers:

1. Flask routes: Receive requests and display pages.
2. Application logic: Validate inputs and enforce status rules.
3. Repository: Save, retrieve, and update database records.
4. SQLite: Permanently store repair inquiries.

### Design Pattern Experiment

We will use the Repository Pattern.

Alternative considered: Put SQL queries directly inside Flask routes.

The Repository Pattern separates database operations from application routes. This makes the code easier to organize, test, and maintain.

The tradeoff is that it creates an additional class and some extra code. For this project, the separation is worth the effort.

## 8. Planned Application Pages

- Home page: Displays the repair inquiry queue.
- New inquiry page: Allows staff to enter a repair request.
- Detail page: Displays the complete saved inquiry.
- Status actions: Allow approved status changes.

## 9. Testing Plan

Automated tests will cover:

- Valid inquiry creation.
- Missing problem descriptions.
- Unsupported bike types.
- Overlong descriptions.
- Overlong preferred-day text.
- Unique inquiry IDs.
- Correct initial status.
- Valid status transitions.
- Rejected status transitions.
- Database persistence after restarting the application.
- Matching status between queue and detail views.

## 10. Deferred Features

- Online booking.
- Customer accounts.
- Payments.
- Repair quotes.
- Inventory management.
- External messaging.
- Public rider access.
- Editing submitted repair details.

## 11. Project Contributions

This is an individual project.

The student is responsible for discovery, planning, architecture, implementation, and testing.

ChatGPT is used as an AI planning and coding assistant. AI assistance does not count as a real teammate or peer review.

A real classmate review, meaningful response, code change, and retest remain pending.

## 12. Evidence and Progress

Customer agreement: `customer-kit/CUSTOMER-NOTES.md`

Implementation status: Not started.

Automated test status: Not run.

Persistence verification: Not run.

Peer review: Pending.
