
# Our simulated customer agreement

This is fictional customer practice, not a real client interview.

- Team members / shared repository: One student working independently; GitHub repository not yet created.
- Selected scenario file and customer: `customer-kit/scenarios/repair-shop.md` — Bench & Bolt, owner Maya Chen.
- Current stage / next conversation: Discovery completed; moving into architecture and development planning.
- Authoritative spec link: Pending.
- Protected finishing week starts: Pending; check the course section schedule before introducing the change request.

## Discovery and scope

- Customer need / intended user: The shop coordinator needs one organized place to enter, review, and track bicycle repair inquiries.
- Two scope options compared:
  - Option A: Staff intake, where the coordinator enters requests and manages the queue.
  - Option B: Rider intake, where riders submit requests through a public form and staff review them.
- Selected option and our reason / tradeoff: Option A — Staff intake. The simulated customer agreed. It provides the needed workflow with one operating role and avoids the additional public-access permission requirements of Option B.

- Three to five agreed stories and checks: Four stories agreed; see the project specification.
  1. Intake: Create a valid repair inquiry, generate an ID, and save it as Pending review. Invalid inputs must not create records.
  2. Review: Find the saved inquiry and its exact details in the coordinator queue, including after restarting the application.
  3. Decision: Accept or decline a pending inquiry, then complete an accepted inquiry. Invalid transitions must be rejected without changing stored data.
  4. Handoff: Show matching saved information and status in the queue and detail view, with an honest next step and no booking or payment claim.

- Status names, allowed transitions and what each status promises:
  - Pending review: New inquiry awaiting a decision.
  - Accepted: The shop agreed to take the repair, but no appointment is reserved.
  - Declined: The shop will not take the repair; terminal status.
  - Completed: The accepted repair is finished; terminal status.
  - Allowed transitions: Pending review → Accepted; Pending review → Declined; Accepted → Completed.
  - All other transitions are rejected.

- Agreed request data:
  - Generated inquiry ID.
  - Synthetic rider label.
  - Bike type: city, road, or other.
  - Problem description: 1–240 nonblank characters.
  - Optional preferred-day text: maximum 40 characters; never treated as a confirmed appointment.
  - Status and creation order.

- Deferred features / synthetic-data boundary: Online booking, customer accounts, payments, quotes, inventory, external messages, public access, and real customer/contact information. Submitted repair details will remain unchanged after creation; staff can update status only through the approved workflow.

- Assumptions explicitly agreed, with who agreed:
  - Local staff-only application operated by a trusted coordinator — agreed in the simulated customer conversation.
  - Submitted request details are not editable in the first version — agreed in the simulated customer conversation.
  - All records will use synthetic data.
  - Technical proposal selected by the student: Python, Flask, SQLite, HTML/CSS, pytest, and a Repository Pattern. This is an implementation decision, not a customer requirement.

- Open questions: Interface layout and detailed implementation choices remain for the student to decide. Protected finishing week start date must be checked against the course schedule.

- Design/development/QA owners and cross-reviewers: One student is responsible for discovery, design, development, and testing. ChatGPT provides AI planning and coding assistance. No real cross-reviewer or classmate review has occurred; real peer review remains pending.

## Change request: Not introduced

- First working slice and actual check links: Not yet evidenced.
- Change introduced / team impact estimate: Pending.
- Implement / defer decision and reason: Pending.
- Customer's simulated scope agreement: Pending.
- Actual implementation / check evidence: Not yet evidenced.

## Final acceptance: Pending

- Chosen revision / reproducible setup: Pending.
- Happy path, rejected action and restart evidence: Not yet evidenced.
- Simulated customer's acceptance / remaining gaps: Pending.
- Real peer issue, meaningful change and retest: Not yet evidenced; AI is not a peer.
- Each member's actual contribution and AI/starter help: Pending.

Keep proposed, agreed, implemented and checked distinct. A recorded agreement is not a passing test. A passing test is not evidence of a real human review.
