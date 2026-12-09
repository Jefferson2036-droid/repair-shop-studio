# Bench & Bolt – Group Customer Studio Project Record

## 1. Project Information

**Project:** Bench & Bolt – Repair Inquiry Manager

**Course:** IS218

**Team members:** Sarosh Aboobakker and Jefferson Rodas

**Repository:** https://github.com/SaroshAboobakker/repair-shop-studio

**Simulated customer:** Maya Chen, owner of the fictional Bench & Bolt neighborhood bike repair shop.

## 2. Customer Problem

The simulated customer described a problem with repair inquiries arriving through scattered paper notes and messages. This made it difficult for staff to organize requests and track their progress.

The proposed solution is a local website that allows shop staff to create repair inquiries, view them in one queue, and update their statuses.

The customer scenario and agreements are documented in `customer-kit/CUSTOMER-NOTES.md`.

## 3. Design Options Considered

Two possible approaches were considered:

**Option A – Staff Intake**

* Shop staff enter repair inquiries.
* Staff review all inquiries in one queue.
* Staff update inquiry statuses.

**Option B – Rider Intake**

* Riders submit inquiries through a public form.
* Staff review and manage incoming requests.
* Public access would require additional server-side protection for staff actions.

**Selected approach: Option A – Staff Intake.**

The staff-only approach was selected because it provides the main workflow with less complexity. It also avoids the additional security requirements of a public submission system.

The simulated customer agreed with this scope.

## 4. Agreed User Stories

### Story 1: Create a Repair Inquiry

As a shop coordinator, I want to enter repair inquiry information so that new requests can be organized.

Expected checks:

* Generate a unique inquiry ID.
* Accept city, road, and other bike types.
* Require a problem description between 1 and 240 characters.
* Allow an optional preferred day of up to 40 characters.
* Reject invalid information without saving a record.

### Story 2: Review the Inquiry Queue

As a shop coordinator, I want to see saved inquiries so that I can review incoming repair requests.

Expected checks:

* Display saved inquiries in a queue.
* Show the inquiry ID, bike type, description, preferred day, and status.
* Display newer inquiries first.
* Preserve saved records after restarting the application.

### Story 3: Manage Inquiry Status

As a shop coordinator, I want to update inquiry statuses so that I can track repair progress.

Allowed transitions:

* Pending review → Accepted
* Pending review → Declined
* Accepted → Completed

Declined and Completed are terminal statuses. Invalid status changes must be rejected without changing the saved record.

### Story 4: View Inquiry Details

As a shop coordinator, I want to open an individual inquiry so that I can review its information and current status.

Expected checks:

* Display the original inquiry information.
* Show the current saved status.
* Keep queue and detail information consistent.
* Avoid claiming that an appointment or payment has been confirmed.

## 5. Data and Business Rules

Each inquiry stores:

* Database ID
* Generated inquiry reference
* Synthetic rider label
* Bike type
* Problem description
* Optional preferred day
* Current status
* Creation timestamp

New inquiries begin as Pending review.

Accepting an inquiry means the shop agrees to take the repair job. It does not confirm an appointment, reserve a time, or charge a payment.

Submitted inquiry details cannot be edited in the first version.

## 6. Architecture and Technology

**Technologies:**

* Python
* Flask
* SQLite
* HTML
* CSS
* pytest

**Architecture:**

Flask Routes → Inquiry Service → Inquiry Repository → SQLite Database

The Flask application handles website requests. The service layer handles validation and business rules. The repository handles database operations.

### Design Pattern Experiment

The Repository Pattern was selected to separate database operations from application routes.

A simpler alternative would have been to place SQL queries directly inside Flask routes.

The Repository Pattern was chosen because it keeps database code organized and makes the application easier to test. Its tradeoff is additional code and structure.

AI suggested this pattern. I reviewed the suggestion and used it because it fit the project's database and testing needs.

If I repeated the project, I would continue separating business rules from database operations while keeping the implementation as simple as possible.

## 7. Team Contributions and Responsibilities

This is a two-person group project. Each team member has assigned responsibilities, and the other member is expected to review that work.

| Team member | Responsibilities | Review responsibility | Status |
|---|---|---|---|
| Sarosh Aboobakker | Customer discovery, scope, requirements, intake form, inquiry queue, status rules, database, README, and PROJECT-RECORD.md | Review Jefferson's pull requests and test his changes | Main application work implemented; review of Jefferson's work pending |
| Jefferson Rodas | Needs Follow-up flag and related tests, GitHub Actions workflow for pytest, and new-user setup instructions | Test Sarosh's application, run the test suite, and trace a request through its status changes | In progress |

**AI assistance:**

* Helped compare design approaches.
* Suggested the Repository Pattern.
* Assisted with code drafting and debugging.
* Helped develop automated tests and project documentation.

I reviewed the generated code, ran the application, and executed the tests. AI assistance does not replace either team member's responsibilities or code review.

## 8. Implementation Progress

**Implemented:**

* Flask website and routes
* SQLite inquiry repository
* Inquiry service and validation
* Repair inquiry creation form
* Inquiry queue
* Individual inquiry details
* Status update actions
* Dark website styling
* Automated application and service tests
* README and project documentation

**Checked:**

* Python compilation completed successfully.
* Manual inquiry creation worked.
* Manual status updates worked.
* Inquiry information remained saved after manually restarting the application, as recorded in the earlier project checks.
* The automated test suite was freshly run and all 14 tests passed.

**Latest automated test result:**

14 passed in 0.11 seconds.

The test output can be reproduced from the project folder with:

`python -m pytest -v`

The automated database reconnection test checks that an inquiry survives a database reconnection. This is separate from the earlier manual application restart check.

## 9. Git and Repository Evidence

Git repository initialized with the `main` branch.

Initial commit: `2d0eb00` – Build Bench and Bolt repair inquiry manager.

Second commit: `50143b3` – Ignore original customer kit archive.

The project is available on GitHub:

https://github.com/SaroshAboobakker/repair-shop-studio

## 10. Scope Boundaries and Limitations

The first version is a local staff-only prototype.

The following features are outside the agreed scope:

* Public rider submissions
* Customer accounts and authentication
* Online appointment booking
* Payments
* Repair quotes
* Inventory management
* External customer messaging
* Editing submitted inquiry details

The application is not intended for public deployment.

## 11. Customer Change Request: Needs Follow-up

Jefferson is responsible for the proposed Needs Follow-up flag and its related tests.

**Status: In progress; not yet implemented or tested.**

The flag is intended to help staff identify inquiries that need another follow-up action. Its final behavior and integration will be documented after the work is completed and reviewed.

## 12. Peer Review and Quality Improvement

**Status: Pending.**

The planned team review has not yet been completed:

* Jefferson still needs to test Sarosh's application, run the test suite, and trace a request through Pending review → Accepted → Completed.
* Sarosh still needs to review and merge Jefferson's pull requests after checking the changes.
* A non-team classmate has not yet completed an independent review.

The planned outside review process is:

1. Ask a classmate to use the application independently.
2. Have them report a specific problem or usability finding.
3. Record the finding in a GitHub issue.
4. Respond to the issue and make a meaningful improvement.
5. Have the classmate retry the relevant workflow.
6. Rerun relevant automated and manual checks.
7. Record the actual results and link the evidence here.

No peer feedback, issue, or improvement is claimed until it happens.

## Review 2 — First Working Slice

The first working slice includes the basic repair inquiry workflow.

**Verified through automated tests:**

* The home page loads.
* A valid inquiry can be submitted.
* Invalid inquiry information is rejected and not saved.
* Service validation checks reject blank descriptions, unsupported bike types, descriptions over 240 characters, and preferred days over 40 characters.
* The database reconnection test confirms that an inquiry remains available after reconnecting to the database.

The earlier manual project checks also recorded successful inquiry creation and saved information after restarting the application.

**Test evidence:** `tests/test_app.py` and `tests/test_services.py`.

**Remaining work:** Jefferson's independent review and the Needs Follow-up change are not done yet.

## Review 3 — Integrated Build

The current application includes inquiry creation, the queue, inquiry details, and status management.

**Verified through automated tests:**

* Allowed status transitions are accepted.
* An invalid status change is rejected.
* A Pending review inquiry cannot move directly to Completed.
* A Declined inquiry cannot change status.
* A Completed inquiry cannot change status.

The latest full test run completed with **14 passed in 0.11 seconds**.

**Team integration work:**

* Jefferson's review of Sarosh's workflow is not done yet.
* Jefferson's Needs Follow-up flag and related tests are in progress.
* The GitHub Actions workflow and new-user setup instructions are in progress.
* Sarosh's review of Jefferson's pull requests is not done yet.

## Review 4 — Improve and Hand Off

**Current test result:** 14 automated tests passed in 0.11 seconds.

**Work completed by Sarosh:** The main Flask application, inquiry form, queue, status rules, database work, and current project documentation.

**Work assigned to Jefferson:** Needs Follow-up flag and tests, GitHub Actions workflow, and new-user setup instructions. This work is still in progress.

**Not done yet:**

* Jefferson's independent review and workflow walkthrough.
* Sarosh's review of Jefferson's pull requests.
* Completion and testing of the Needs Follow-up flag.
* Completion and verification of the GitHub Actions workflow.
* Final new-user setup instructions.
* Independent review by a non-team classmate.
* A GitHub issue based on that classmate's feedback.
* A documented improvement and classmate retry.
* Final simulated customer handoff and acceptance.

These items will be updated only after the work and reviews actually happen.

## 13. Final Handoff

**Current result:** The main repair inquiry workflow has been implemented, and the latest 14-test automated suite has passed.

**Remaining work:**

* Complete the team's assigned work and reviews.
* Finish the Needs Follow-up feature and related tests.
* Complete and verify setup instructions and GitHub Actions.
* Complete the non-team classmate review and evidence-based improvement.
* Complete final documentation and handoff.

The simulated customer's approval of the requirements is not the same as proof of real-world customer acceptance.

The final handoff will distinguish implemented features, verified checks, known limitations, and unfinished work.
