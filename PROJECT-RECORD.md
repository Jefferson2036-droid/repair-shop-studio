# Bench & Bolt – Group Customer Studio Project Record

## 1. Project Information

**Project:** Bench & Bolt – Repair Inquiry Manager
**Course:** IS218
**Student:** Sarosh Aboobakker
**Team:** Individual project
**Repository:** https://github.com/SaroshAboobakker/repair-shop-studio

**Selected customer:** Maya Chen, fictional owner of Bench & Bolt, a neighborhood bike repair shop.

## 2. Customer Problem

The simulated customer described a problem with repair inquiries arriving through scattered paper notes and messages. This made it difficult for staff to organize requests and track their progress.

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

## 7. Contributions

This is an individual project.

**Student responsibilities:**

* Customer discovery and scope decisions
* Requirements and user stories
* Architecture and design decisions
* Python and Flask implementation
* Database implementation
* Website templates and styling
* Automated testing
* Manual testing
* Git and GitHub documentation

**AI assistance:**

* Helped compare design approaches.
* Suggested the Repository Pattern.
* Assisted with code drafting and debugging.
* Helped develop automated tests and project documentation.

I reviewed the generated code, ran the application, and executed the tests.

No real classmate cross-review has been completed yet.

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
* Inquiry information remained saved after restarting the application.
* Automated test suite passed all 14 tests.

**Automated test result:**

14 passed in 0.11 seconds.

The test output is available in the local project history and can be reproduced with:

`python -m pytest -v`

## 9. Git and Repository Evidence

Git repository initialized with the `main` branch.

Initial commit: `2d0eb00` – Build Bench and Bolt repair inquiry manager.

Second commit: `50143b3` – Ignore original customer kit archive.

The project was pushed to GitHub:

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

## 11. Customer Change Request

The optional Needs Follow-up flag has not been introduced or implemented.

Its scope and timing remain undecided. It will not be added without checking the course's protected finishing-week requirements and documenting the decision.

## 12. Peer Review and Quality Improvement

**Status: Pending.**

A real classmate has not yet completed an uncoached review.

Next steps:

1. Ask a classmate to use the application independently.
2. Have them report a specific problem or usability finding.
3. Record the finding in a GitHub issue.
4. Respond to the issue and make a meaningful improvement.
5. Rerun relevant automated and manual checks.
6. Record the actual results and link the evidence here.

No peer feedback, issue, or improvement is claimed until it happens.

## 13. Final Handoff

**Current result:** The main repair inquiry workflow has been implemented and the 14-test automated suite has passed.

**Remaining work:**

* Real classmate review
* GitHub issue and response
* Evidence-based improvement and retesting
* Final customer acceptance conversation
* Final documentation and handoff

The simulated customer's approval of the requirements is not the same as proof of real-world customer acceptance.

The final handoff will distinguish implemented features, verified checks, known limitations, and unfinished work.

