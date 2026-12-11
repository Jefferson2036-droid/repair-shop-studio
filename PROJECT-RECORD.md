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
| Sarosh Aboobakker | Customer discovery, scope, requirements, intake form, inquiry queue, status rules, database, README, and PROJECT-RECORD.md | Jefferson's pull requests: runs the tests and the setup steps, traces a request on the new screens | Built. Reviewed and approved Jefferson's dashboard ([PR #2](https://github.com/SaroshAboobakker/repair-shop-studio/pull/2)) and the issue #3 fix ([PR #4](https://github.com/SaroshAboobakker/repair-shop-studio/pull/4)); reviews of PRs #5–#6 pending |
| Jefferson Rodas | Review 1 team plan ([PR #1](https://github.com/SaroshAboobakker/repair-shop-studio/pull/1)); service desk dashboard with staff sign-in, three staff profiles and activity log ([PR #2](https://github.com/SaroshAboobakker/repair-shop-studio/pull/2)); fix from the classmate review ([PR #4](https://github.com/SaroshAboobakker/repair-shop-studio/pull/4)); GitHub Actions test run and new-user setup steps ([PR #5](https://github.com/SaroshAboobakker/repair-shop-studio/pull/5)); decision on the Needs Follow-up change request (Section 11) | Sarosh's application: runs the test suite, traces a request through Pending review → Accepted → Completed, tries a rejected change, restarts the app | Dashboard merged after Sarosh's review. Review of Sarosh's workflow done (Section 12). PR #4 merged after Sarosh's review; PR #5 waiting for Sarosh's review |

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

**Latest automated test result (Dec 9, fresh clone of `main` at `7f97f5d`):**

35 passed in 5.5 seconds. (14 of these are Sarosh's original tests; 21 were added with the dashboard and staff sign-in.)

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

**Simulated customer's request** (from `customer-kit/scenarios/repair-shop.md`, AI role-play, not a real client): "Could I mark a pending inquiry **Needs follow-up**, so I can find the questions I still need to ask?" A yes/no flag, not another status: off by default, set or cleared only while Pending review, read-only after that, survives a restart, and the same in the list and the detail view.

**Our estimate of the effect** (written by Jefferson, checked by Sarosh in the pull request):

| Area | What would change |
|---|---|
| Data | A new `needs_follow_up` column on `inquiries` (default off), plus a way to add it to databases that already exist |
| Interface | A set/clear control on the detail panel while Pending review; a read-only badge after; a marker in the queue so the coordinator can find flagged inquiries |
| Checks | About five new tests: default off; set and clear only while Pending review; read-only after Accepted or Declined; survives a restart; list and detail agree. Status rules must not change |

**Decision: deferred, with a reason.** The customer kit says the change must not be introduced during the protected finishing week, and that new scope is deferred once that week starts. Our section's finishing week began with the Dec 2 and Dec 4 build-and-rehearse classes, and demos are Dec 9 and Dec 11, so we are in it. Adding a new column, control and tests now would risk the working, tested workflow right before the demo. The kit allows deferring with a reason.

**Not done:** the flag is not built and not tested. It is the first item in the backlog below.

**Backlog**

1. Needs Follow-up flag (as estimated above).
2. Limit repeated wrong passwords on sign-in.
3. Private passwords per person instead of public demo passwords.

## 12. Peer Review and Quality Improvement

**Status: Team reviews done for the merged work; classmate retry done.**

* **Sarosh reviewed Jefferson's dashboard** ([PR #2](https://github.com/SaroshAboobakker/repair-shop-studio/pull/2), approved Dec 9): all 35 tests passed; signed in as Jordan Lee, created a city-bike inquiry, saw it as Pending review, accepted and completed it, and saw the activity log name Jordan Lee; a blank problem description was rejected; after restarting the app the completed inquiry was still saved.
* **Jefferson reviewed Sarosh's workflow** (Dec 9, fresh clone of `main` at `7f97f5d`; see below).
* **Sarosh reviewed the issue #3 fix** ([PR #4](https://github.com/SaroshAboobakker/repair-shop-studio/pull/4), approved Dec 10): confirmed the plan now says all three profiles can do the coordinator tasks and the classmate review is recorded; all 35 tests passed.
* **Sarosh's review of PR #5:** not done yet.
* A non-team classmate review has started: see **Classmate review: issue #3** below.

### Jefferson's review of Sarosh's workflow

Run on Dec 9 against a fresh clone of `main`, with an automated browser script (Playwright driving Chrome) that clicks through the app like a person would, then by restarting the app process.

| Check | Result |
|---|---|
| `python -m pytest -v` | 35 passed |
| Opening the app without signing in | Sent to the sign-in page |
| Sign in as `jordan.desk`, create a city-bike inquiry ("Rear brake squeaks when stopping") | Saved as Pending review with a BB- reference; shown in the Pending review queue |
| Save an inquiry with a blank problem | Refused with "Problem description is required."; inquiry count stayed at 1 |
| Send Pending review → Completed directly (a request the page never offers) | Refused; status stayed Pending review |
| Accept, then mark completed | Accepted, then Completed; activity log: Created, Accepted, Completed, each by Jordan Lee |
| Stop the app process and start it again | Same inquiry still shown as Completed |

**Finding:** none that needed a change. The status rules held when the request skipped a step, which is the case the page never shows a button for.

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
- **Retry (Dec 11, [comment on issue #3](https://github.com/SaroshAboobakker/repair-shop-studio/issues/3)):** the reviewer reread the updated "Customer and option" section and confirmed it is now clear that all three demo accounts have the same permissions, so the front-desk account can do the coordinator tasks. That resolves the original feedback. They also got the app running on a local server, but their browser disconnected before they could check that a request stayed in the queue after a restart, so the restart was **not** verified in this retry (it is covered by our own checks in this section).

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

**Goal:** a valid customer request is saved and appears in the coordinator's queue; an invalid one is refused; it survives a restart.

| What | Evidence |
|---|---|
| Enter a valid request and find it in the queue | Jefferson's review (Section 12); Mo's classmate review ([issue #3](https://github.com/SaroshAboobakker/repair-shop-studio/issues/3)); `test_valid_inquiry_can_be_submitted` |
| Invalid entry refused, nothing saved | Blank problem refused in both reviews; `test_invalid_inquiry_is_not_saved`, `test_reject_blank_description` and the other validation tests |
| Still there after restart | Jefferson restarted the app process; Sarosh restarted the app in his PR #2 review; `test_inquiry_survives_database_reconnection` |
| Who built / who checked | Intake, queue and storage built by Sarosh, checked by Jefferson. Dashboard screens built by Jefferson, checked by Sarosh (PR #2) |
| Design pattern | **Repository pattern** (Section 6): routes call `InquiryService`, which calls `InquiryRepository`, the only code that talks to SQLite. The new `StaffRepository` follows the same pattern, so sign-in did not add SQL to the routes |
| Real classmate tried the task | Mo (moo29-sketch), [issue #3](https://github.com/SaroshAboobakker/repair-shop-studio/issues/3) |

**Tests:** 35 passed (Dec 9).

**Classmate's own browser run:** their first pass used Flask's test client; on the retry they started the app locally but their browser disconnected before the restart check (Section 12).

## Review 3 — Integrated Build

**Goal:** follow one request through the agreed steps.

1. **Stored:** created by Jordan Lee as Pending review, saved in SQLite with an inquiry reference and an activity entry.
2. **In the queue:** shown in the repair queue and under the Pending review filter, newest first.
3. **Status changes:** Accepted, then Completed, each recorded in the activity log with the person's name. The detail panel shows only the buttons the current status allows.
4. **Handoff:** the queue and the detail panel show the same saved status; the panel says accepting does not book a time or take payment.
5. **Rejected action:** a direct Pending review → Completed request is refused and nothing changes (`test_cannot_complete_pending_inquiry`, `test_website_rejects_invalid_status_change`, `test_rejected_status_change_adds_no_activity`, and Jefferson's review).
6. **Restart:** still Completed after restarting.

**Customer's requested change:** Needs Follow-up flag, **deferred with a reason** (Section 11).

**Real peer, kept separate from the simulated customer:** Mo's review is in Section 12 and [issue #3](https://github.com/SaroshAboobakker/repair-shop-studio/issues/3). Nothing from the simulated customer is presented as real feedback.

**Teammate checks:** Sarosh checked the dashboard (PR #2). Jefferson checked Sarosh's workflow (Section 12).

## Review 4 — Improve and Hand Off

**Setup steps and one task for someone outside the team:** README, "How to Run the Application" and "Try it: one task for a new person" ([PR #5](https://github.com/SaroshAboobakker/repair-shop-studio/pull/5)).

**Real peer review loop**

| Step | Status |
|---|---|
| Classmate's issue | [Issue #3](https://github.com/SaroshAboobakker/repair-shop-studio/issues/3): the plan calls intake a coordinator job, but the reviewer used the front-desk login |
| Our fix | [PR #4](https://github.com/SaroshAboobakker/repair-shop-studio/pull/4): the plan now says the coordinator is a job, not a permission, and all three profiles can do every coordinator task |
| Classmate's retry | **Done (Dec 11).** Mo reread the plan and confirmed the permissions question is resolved. He also started the app locally; his browser disconnected before he could check the restart |

**Simulated customer check (AI role-play, labeled separately):** the four agreed stories are covered by the app and the tests. A final acceptance conversation with the simulated customer has **not** been held yet; when it is, it will ask for one city-bike inquiry from creation to Completed, a rejected attempt to complete a pending inquiry, and what survives a restart (the kit's acceptance prompt).

**Actual tests:** 35 passing locally on Dec 9. The GitHub Actions run is added in PR #5 and will run on every push once merged.

**Who did what**

| Person | Built | Checked |
|---|---|---|
| Sarosh | Intake, queue, status rules, SQLite repository, original 14 tests, README team section | Jefferson's dashboard and sign-in (PR #2) |
| Jefferson | Review 1 plan, service desk dashboard, staff sign-in and profiles, activity log, 21 new tests, fix for issue #3, GitHub test run, setup steps, change-request decision | Sarosh's workflow (Section 12) |

**Still needs work:** a classmate-run restart check in a browser (Mo's browser disconnected; our own restart checks passed); Sarosh's review of PR #5 and this record update; the first green GitHub Actions run; the final simulated customer acceptance; the Needs Follow-up flag (deferred).

## 13. Final Handoff

**Current result:** a working staff tool for Bench & Bolt. Staff sign in, enter repair inquiries, find them in a filterable queue, accept, decline or complete them under the agreed rules, and see who did what. Data survives a restart. 35 tests pass.

**Implemented and checked:** the four agreed stories, staff sign-in, activity log (Sections 8, 12 and Reviews 2–4).

**Known limits:** public demo passwords; no limit on wrong password attempts; local prototype only, not for public deployment; Needs Follow-up flag deferred.

**Unfinished:** listed under Review 4, "Still needs work."

The simulated customer's approval of the requirements is not the same as proof of real-world customer acceptance.

The final handoff will distinguish implemented features, verified checks, known limitations, and unfinished work.
