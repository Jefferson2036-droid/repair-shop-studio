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

| Team member | Built | Reviews | Status |
|---|---|---|---|
| Sarosh Aboobakker | Customer discovery, scope, requirements, intake form, inquiry queue, status rules, database, README, and PROJECT-RECORD.md | Jefferson's pull requests: runs the tests and the setup steps, traces a request on the new screens | Main application work implemented; review of Jefferson's work pending |
| Jefferson Rodas | Review 1 team plan; service desk dashboard with staff sign-in, three staff profiles and activity log (PR #2, built; waiting for Sarosh's review); GitHub Actions workflow for pytest; new-user setup instructions; written decision on the Needs Follow-up change request | Sarosh's application: runs the test suite, traces a request through Pending review → Accepted → Completed, tries a rejected change, restarts the app | In progress |

See **Review 1 — Plan** for how each part is checked.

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

**Team decision (Dec 9): staff sign-in.** The simulated customer did not ask for this, so it is a team decision, not a customer agreement. We added a staff sign-in so the dashboard behaves like a real employee tool and staff actions are not open to anyone who opens the page. Scope stays small: three fictional staff profiles (Avery Brooks, shop coordinator; Jordan Lee, front desk; Sam Patel, mechanic) created from the terminal with `seed_staff.py`, no sign-up page, demo passwords listed in the README so classmates and the instructor can sign in (stored only as hashes in the database), every page behind sign-in, and a check on every form (CSRF token). For the classmate review, the reviewer signs in as one of these profiles.

**Dashboard design (Dec 9).** Jefferson mocked up three directions (split "service desk", status columns, and a shop-floor overview) and chose the service desk: the queue on the left and the selected inquiry on the right, so a coordinator can review and decide without leaving the page. It adds search, status filters, a progress bar per inquiry, and an activity log that saves who created an inquiry and who changed its status (new `inquiry_events` table). Status rules and validation are unchanged; a rejected status change adds no activity.

Known limit: the demo passwords are public, which is fine for fictional class data but not for a real shop. Not included: a sign-up or password-reset screen, different permissions per role, and limiting repeated wrong passwords.

## 11. Customer Change Request: Needs Follow-up

Jefferson is responsible for the proposed Needs Follow-up flag and its related tests.

**Status: In progress; not yet implemented or tested.**

The flag is intended to help staff identify inquiries that need another follow-up action. Its final behavior and integration will be documented after the work is completed and reviewed.

## 12. Peer Review and Quality Improvement

**Status: Pending.**

The planned team review has not yet been completed:

* Jefferson still needs to test Sarosh's application, run the test suite, and trace a request through Pending review → Accepted → Completed.
* Sarosh still needs to review and merge Jefferson's pull requests after checking the changes.
* A non-team classmate review has started: see **Classmate review: issue #3** below.

The planned outside review process is:

1. Ask a classmate to use the application independently.
2. Have them report a specific problem or usability finding.
3. Record the finding in a GitHub issue.
4. Respond to the issue and make a meaningful improvement.
5. Have the classmate retry the relevant workflow.
6. Rerun relevant automated and manual checks.
7. Record the actual results and link the evidence here.

No peer feedback, issue, or improvement is claimed until it happens.

### Classmate review: issue #3

**Real peer (not a teammate):** moo29-sketch, Dec 9. [Issue #3](https://github.com/SaroshAboobakker/repair-shop-studio/issues/3).

- **Finding:** the Review 1 plan calls intake and queue management coordinator tasks, but the review used the front-desk profile. The README says all three profiles have the same permissions; the plan did not. Suggested adding that sentence to the plan.
- **What the reviewer confirmed worked:** signed in as front desk, created a city-bike inquiry for a squeaking rear brake and found it in the queue; a blank description was rejected and not saved; accepted and completed the inquiry; a separate Pending review inquiry offered no Complete action; the inquiry was still there after starting a fresh app on the same database file.
- **Limits the reviewer reported:** used a ZIP copy and an existing Flask install because their environment could not reach GitHub or download packages; the walkthrough was AI-assisted with Flask's test client; no live browser test and no Ctrl+C restart.
- **Our decision:** act. Added a sentence to the Review 1 plan saying the coordinator is a job, not a permission, and that all three profiles can do every coordinator task.
- **Retry:** not done yet. The reviewer will reread the plan, and if possible repeat the task in a browser with a Ctrl+C restart, then comment on issue #3.

## Review 1 — Plan

**Team:** Sarosh Aboobakker and Jefferson Rodas.
**Simulated customer:** Maya Chen, owner of Bench & Bolt (fictional, from `customer-kit/scenarios/repair-shop.md`). Anything Maya "said" is simulated and labeled that way.

### Customer and option

- **Simulated customer need:** one place for the shop coordinator to enter, review and track repair inquiries instead of paper notes.
- **Options compared:** A — staff intake (the coordinator enters requests and runs the queue) vs. B — rider intake (riders use a public form, staff review it).
- **Our choice:** Option A. It covers the whole workflow with one role and avoids protecting staff actions from the public, which Option B would need. Simulated customer agreed.
- **Who counts as "the coordinator" in the app:** the coordinator is a job, not a separate permission. All three staff demo profiles (Avery Brooks, shop coordinator; Jordan Lee, front desk; Sam Patel, mechanic) can enter, review, accept, decline and complete inquiries. The role is only a label, and the activity log uses the person's name. So a reviewer signed in as front desk can do every coordinator task in these stories. (Added after classmate review, [issue #3](https://github.com/SaroshAboobakker/repair-shop-studio/issues/3).)

### User stories (4)

See Section 4 and `SPEC.md` for the full checks.

1. **Intake:** create a valid inquiry with an ID, saved as Pending review; invalid input saves nothing.
2. **Queue:** find the saved inquiry in the coordinator's queue, also after a restart.
3. **Decision:** Pending review → Accepted or Declined; Accepted → Completed. Every other change is rejected and nothing is saved.
4. **Handoff:** queue and detail show the same saved status, with a clear next step and no booking or payment promise.

### Data and statuses

- **Saved per inquiry:** ID, inquiry reference, fictional rider label, bike type (city / road / other), problem (1–240 characters), optional preferred day (up to 40), status, created time.
- **Statuses:** Pending review → Accepted / Declined; Accepted → Completed. Declined and Completed are final.

### How one story becomes a feature and a check

| Story | Feature | Check |
|---|---|---|
| 3. Decision | `ALLOWED_TRANSITIONS` in `services.py`, and the Accept / Decline / Complete buttons on the detail page | `test_cannot_complete_pending_inquiry`, `test_website_rejects_invalid_status_change` |
| 2. Queue (restart) | `InquiryRepository` saves to SQLite | `test_inquiry_survives_database_reconnection` |

### Who owns what

| Part | Owner | Reviewer | How the reviewer checks it |
|---|---|---|---|
| Intake, queue, status rules, database | Sarosh | Jefferson | Runs the 14 tests; traces one city-bike inquiry from creation to Completed, tries Pending review → Completed, restarts the app |
| Employee dashboard layout | Jefferson | Sarosh | Reviews the pull request; runs the tests; does the same trace on the new screens |
| GitHub test run, setup and handoff steps | Jefferson | Sarosh | Follows the setup steps on his own laptop from a fresh clone |
| Change request decision | Jefferson | Sarosh | Reads the decision and reason before it goes in the record |

Design: Jefferson (dashboard) and Sarosh (first screens). Coding: split as above. Testing: each owner writes tests for their part; the reviewer runs them.

### Checks we plan to run

- **Keyboard:** reach every link, button and form field with Tab, and use them with Enter or Space.
- **Phone:** use the queue, the form and the detail page at 375 px wide with no sideways scrolling.
- **Privacy:** fictional rider labels only; no names, phone numbers or emails (the form already says so).
- **Measure:** how long a first-time person takes to enter an inquiry and find it in the queue, timed during the classmate review.
- **Tool:** pytest, plus the GitHub test run on every push.

### Classmate review of the plan

**Not done yet.** A classmate outside our team will open this plan or try one story, and file a GitHub issue on what's confusing. We will answer it there (act, investigate, defer or decline), link any change, and ask them to retry before closing it.

### What changed, what we checked, what's next

- **Changed:** project is now a team of two, with an owner and a different reviewer for each part.
- **Checked:** the 14 existing tests pass (`python -m pytest -v`, Dec 9).
- **Next:** Jefferson's review of the existing code, the employee dashboard, and the classmate review.

AI was used to review this plan against the customer kit and to draft this section. We chose the scope and the split ourselves.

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
